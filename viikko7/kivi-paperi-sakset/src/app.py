import hmac
import os
import secrets
import signal
import threading
from flask import abort, Flask, redirect, render_template, request, session, url_for
from pelitehdas import Pelitehdas

PELIMOODIT = {
    "a": "Ihmistä vastaan",
    "b": "Tekoälyä vastaan",
    "c": "Parannettua tekoälyä vastaan",
}

SIIRTOJEN_NIMET = {
    "k": "Kivi",
    "p": "Paperi",
    "s": "Sakset",
}


def _pysayta_prosessi():
    os.kill(os.getpid(), signal.SIGINT)


def create_app(pysayta=None):
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
    pelit = {}
    sammutus_funktio = pysayta or _pysayta_prosessi

    def csrf_token():
        if "csrf_token" not in session:
            session["csrf_token"] = secrets.token_urlsafe(32)
        return session["csrf_token"]

    @app.context_processor
    def csrf_context():
        return {"csrf_token": csrf_token}

    @app.before_request
    def tarkista_csrf():
        if request.method != "POST":
            return None

        pyynnon_token = request.form.get("csrf_token", "")
        istunnon_token = session.get("csrf_token", "")
        if not pyynnon_token or not hmac.compare_digest(pyynnon_token, istunnon_token):
            abort(403)
        return None

    def hae_pelitila():
        peli_id = session.get("peli_id")
        if not peli_id:
            return None
        return pelit.get(peli_id)

    def luo_uusi_pelitila(pelimoodi):
        peli = Pelitehdas.luo_peli(pelimoodi)
        if peli is None:
            return None

        peli_id = session.get("peli_id") or secrets.token_urlsafe(16)
        session["peli_id"] = peli_id
        pelit[peli_id] = {
            "peli": peli,
            "pelimoodi": pelimoodi,
            "pelimoodi_nimi": PELIMOODIT[pelimoodi],
            "odottava_ekan_siirto": None,
        }
        return pelit[peli_id]

    def renderoi_peli(tila, virhe=None, status=200):
        peli = tila["peli"]
        viimeisin = None
        if peli.viimeisin_kierros is not None:
            eka, toka = peli.viimeisin_kierros
            viimeisin = {
                "eka": SIIRTOJEN_NIMET.get(eka, eka),
                "toka": SIIRTOJEN_NIMET.get(toka, toka),
            }

        return (
            render_template(
                "peli.html",
                pelimoodi=tila["pelimoodi"],
                pelimoodi_nimi=tila["pelimoodi_nimi"],
                on_kaksinpeli=peli.on_kaksinpeli,
                odottaa_toista=tila["odottava_ekan_siirto"] is not None,
                tuomari=peli.tuomari,
                viimeisin=viimeisin,
                peli_ohi=peli.peli_ohi,
                voittaja=peli.voittaja(),
                virhe=virhe,
            ),
            status,
        )

    @app.get("/")
    def etusivu():
        return render_template("index.html", pelimoodit=PELIMOODIT)

    @app.post("/aloita")
    def aloita_peli():
        pelimoodi = request.form.get("pelimoodi", "").strip().lower()
        if pelimoodi not in PELIMOODIT:
            return (
                render_template(
                    "index.html",
                    pelimoodit=PELIMOODIT,
                    virhe="Virheellinen pelimuoto. Valitse a, b tai c.",
                ),
                400,
            )

        luo_uusi_pelitila(pelimoodi)
        return redirect(url_for("peli_nakyma"))

    @app.get("/peli")
    def peli_nakyma():
        tila = hae_pelitila()
        if tila is None:
            return redirect(url_for("etusivu"))
        return renderoi_peli(tila)

    @app.post("/siirto")
    def tee_siirto():
        tila = hae_pelitila()
        if tila is None:
            return redirect(url_for("etusivu"))

        peli = tila["peli"]
        if peli.peli_ohi:
            return redirect(url_for("peli_nakyma"))

        siirto = request.form.get("siirto", "").strip().lower()
        if not peli.onko_ok_siirto(siirto):
            return renderoi_peli(
                tila,
                virhe="Virheellinen siirto! Sallitut siirrot ovat k, p ja s.",
                status=400,
            )

        if peli.on_kaksinpeli:
            if tila["odottava_ekan_siirto"] is None:
                tila["odottava_ekan_siirto"] = siirto
            else:
                ekan_siirto = tila["odottava_ekan_siirto"]
                tila["odottava_ekan_siirto"] = None
                peli.pelaa_kierros(ekan_siirto, siirto)
        else:
            peli.pelaa_kierros(siirto)

        return redirect(url_for("peli_nakyma"))

    @app.post("/lopeta")
    def lopeta_peli():
        tila = hae_pelitila()
        if tila is None:
            return redirect(url_for("etusivu"))

        tila["odottava_ekan_siirto"] = None
        tila["peli"].lopeta()
        return redirect(url_for("peli_nakyma"))

    @app.post("/uusi")
    def uusi_peli():
        tila = hae_pelitila()
        if tila is None:
            return redirect(url_for("etusivu"))

        luo_uusi_pelitila(tila["pelimoodi"])
        return redirect(url_for("peli_nakyma"))

    @app.post("/sulje")
    def sulje_sovellus():
        threading.Timer(0.2, sammutus_funktio).start()
        return render_template("suljettu.html")

    return app


app = create_app()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5001"))
    app.run(host="127.0.0.1", port=port, debug=False)
