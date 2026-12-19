from tuomari import Tuomari


class KiviPaperiSakset:
    SALLITUT_SIIRROT = ("k", "p", "s")
    VOITTORAJA = 3

    def __init__(self):
        self.tuomari = Tuomari()
        self.viimeisin_kierros = None
        self.peli_ohi = False

    @property
    def on_kaksinpeli(self):
        return False

    def pelaa(self):
        self.tuomari = Tuomari()
        self.viimeisin_kierros = None
        self.peli_ohi = False

        ekan_siirto = self._ensimmaisen_siirto()
        tokan_siirto = self._toisen_siirto(ekan_siirto)

        while self._onko_ok_siirto(ekan_siirto) and self._onko_ok_siirto(tokan_siirto):
            self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
            print(self.tuomari)
            if self._onko_voittaja_selvilla():
                break
            ekan_siirto = self._ensimmaisen_siirto()
            tokan_siirto = self._toisen_siirto(ekan_siirto)

        self.peli_ohi = True
        print("Kiitos!")
        print(self.tuomari)

    def pelaa_kierros(self, ekan_siirto, tokan_siirto=None):
        if self.peli_ohi or not self._onko_ok_siirto(ekan_siirto):
            return False

        if tokan_siirto is None:
            tokan_siirto = self._valitse_toisen_siirto(ekan_siirto)

        if not self._onko_ok_siirto(tokan_siirto):
            return False

        self.tuomari.kirjaa_siirto(ekan_siirto, tokan_siirto)
        self.viimeisin_kierros = (ekan_siirto, tokan_siirto)
        if self._onko_voittaja_selvilla():
            self.peli_ohi = True
        return True

    def voittaja(self):
        if not self._onko_voittaja_selvilla():
            return None
        if self.tuomari.ekan_pisteet > self.tuomari.tokan_pisteet:
            return 1
        return 2

    def _onko_voittaja_selvilla(self):
        return (
            self.tuomari.ekan_pisteet >= self.VOITTORAJA and self.tuomari.ekan_pisteet >= self.tuomari.tokan_pisteet + 2
            or self.tuomari.tokan_pisteet >= self.VOITTORAJA and self.tuomari.tokan_pisteet >= self.tuomari.ekan_pisteet + 2
        )

    def lopeta(self):
        self.peli_ohi = True

    def onko_ok_siirto(self, siirto):
        return self._onko_ok_siirto(siirto)

    def _ensimmaisen_siirto(self):
        return input("Ensimmäisen pelaajan siirto: ")

    # tämän metodin toteutus vaihtelee eri pelityypeissä
    def _toisen_siirto(self, ensimmaisen_siirto):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _valitse_toisen_siirto(self, ensimmaisen_siirto):
        raise Exception("Tämä metodi pitää korvata aliluokassa")

    def _onko_ok_siirto(self, siirto):
        return siirto in self.SALLITUT_SIIRROT
