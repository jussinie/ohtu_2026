---
name: ui-testaus
description: 'Testaa Kivi-Paperi-Sakset -sovelluksen web-käyttöliittymän selaimella Playwright MCP:n avulla. Käytä kun käyttöliittymää tai sovellusta on muutettu, tai kun pyydetään testaamaan, tarkastamaan tai varmistamaan, toimiiko käyttöliittymä tai sovellus.'
---

# Käyttöliittymän testaus selaimella

Tämä ohje opastaa testaamaan Kivi–Paperi–Sakset -web-sovelluksen käyttöliittymän oikealla selaimella käyttäen Playwright MCP -palvelinta (`.vscode/mcp.json`).

## Periaatteet

- Testaa sovellusta aidosti selaimen kautta Playwright MCP -työkaluilla (navigointi, klikkaukset, sivun tilan tarkastus, konsoliviestit ja tarvittaessa kuvakaappaukset).
- Älä muokkaa sovelluksen lähdekoodia pelkän testauspyynnön yhteydessä, ellei käyttäjä erikseen pyydä korjaamaan löydettyjä vikoja.
- Käytä komentojen ajamiseen aina `uv`-työkalua. **Älä koskaan käytä porttia `5000`** (varattu macOS:ssä AirPlay Receiverille).

## 1. Sovelluksen käynnistys

1. Tarkista ensin, vastaako sovellus jo osoitteessa `http://127.0.0.1:5001/`.
2. Jos palvelin ei ole käynnissä, käynnistä se taustaprosessina projektin juuresta:
   ```bash
   PORT=5001 uv run python src/app.py
   ```
   (Jos portti `5001` on varattu toiselle prosessille, käytä vapaata porttia kuten `5002` tai `8000` ympäristömuuttujalla `PORT`.)
3. Odota kunnes etusivu vastaa HTTP 200 -tilalla ennen selaintestien aloittamista.

## 2. Testattavat skenaariot

Avaa sovellus selaimessa (`http://127.0.0.1:5001`) ja käy läpi seuraavat tarkistukset:

### A. Etusivu (`/`)
- Tarkista, että sivulla näkyvät otsikot `Kivi–Paperi–Sakset` ja `Valitse pelimuoto`.
- Tarkista, että kaikki kolme pelimuotoa ovat näkyvissä ja valittavissa:
  - `Ihmistä vastaan`
  - `Tekoälyä vastaan`
  - `Parannettua tekoälyä vastaan`
- Tarkista, että `Sulje sovellus` -painike näkyy etusivulla.

### B. Pelimuoto 1: Ihmistä vastaan
1. Aloita peli valitsemalla `Ihmistä vastaan`.
2. Tarkista alkutilanne: pisteet `0` – `0`, tasapelit `0`, ja vuorokehote `Ensimmäisen pelaajan vuoro`.
3. Pelaa kierroksia vuorotellen (ensimmäisen pelaajan siirron jälkeen tulee näkyä kehote `Ensimmäinen pelaaja valitsi siirtonsa. Toisen pelaajan vuoro`):
   - Tarkista, että voitto, häviö ja tasapeli päivittävät pistetaulun (`Pelaaja 1`, `Tasapelit`, `Pelaaja 2`) ja `#viimeisin-kierros`-tekstin oikein.
4. Testaa pelin päättymissääntö (**vähintään 3 voittoa ja vähintään 2 voiton ero**):
   - Pelaa peli loppuun asti (varmista mahdollisuuksien mukaan myös jatkopallo, esim. `3–2` ei vielä lopeta peliä, vaan vasta 2 voiton ero kuten `4–2` tai `5–3`, tai pelaa suoraan `3–0`/`3–1`).
   - Tarkista, että pelin päätyttyä näkyy voittajailmoitus (`Pelaaja 1 voitti pelin!` tai `Pelaaja 2 voitti pelin!`) ja lopputulos.
   - Tarkista, että siirtopainikkeet (`Kivi`, `Paperi`, `Sakset`) katoavat ja niiden tilalla näkyvät `Pelaa uudelleen` ja `Palaa valikkoon`.
5. Testaa `Pelaa uudelleen`: varmista, että pisteet nollautuvat (`0` – `0`, tasapelit `0`) ja siirtopainikkeet palaavat näkyviin.
6. Palaa etusivulle linkistä `Vaihda pelimuotoa`.

### C. Pelimuoto 2: Tekoälyä vastaan
1. Aloita peli valitsemalla `Tekoälyä vastaan`.
2. Pelaa vähintään yksi kokonainen peli loppuun asti (3 voittoon vähintään 2 voiton erolla).
3. Tarkista jokaisen kierroksen jälkeen, että pisteet ja `#viimeisin-kierros` (`Tietokone valitsi ...`) päivittyvät oikein (yksinkertainen tekoäly kiertää järjestyksessä `Paperi` → `Sakset` → `Kivi`).
4. Tarkista lopputulos ja voittajailmoitus (`Pelaaja 1 voitti pelin!` tai `Tietokone voitti pelin!`).
5. Palaa etusivulle painikkeesta `Palaa valikkoon`.

### D. Pelimuoto 3: Parannettua tekoälyä vastaan
1. Aloita peli valitsemalla `Parannettua tekoälyä vastaan`.
2. Pelaa kokonainen peli loppuun asti (3 voittoon vähintään 2 voiton erolla).
3. Tarkista, että tekoäly vastaa siirtoihin, pistetilanne ja `#viimeisin-kierros` päivittyvät oikein, ja peli päättyy voittajailmoitukseen.
4. Aloita uusi peli (`Pelaa uudelleen`), pelaa yksi kierros ja testaa `Lopeta peli` -painike:
   - Varmista, että näkyviin tulee `Kiitos pelaamisesta!` sekä lopputulos ja että siirtopainikkeet katoavat.
5. Palaa etusivulle (`Palaa valikkoon`).

### E. Virheelliset syötteet
Testaa, että palvelinpuolen syötteiden validointi toimii ja käyttöliittymä näyttää selkeän virheilmoituksen (käyttöliittymän napeissa on vain sallitut arvot, joten lähetä virheellinen arvo selaimessa esim. muokkaamalla lomakkeen painikkeen `value`-attribuuttia väliaikaisesti ennen klikkausta tai lähettämällä lomake samassa istunnossa `csrf_token`-arvolla):
1. **Virheellinen pelimuoto (`/aloita`):** Lähetä `pelimoodi=z` etusivulta. Varmista, että vastaus on HTTP `400` ja sivulla näkyy virheilmoitus `Virheellinen pelimuoto. Valitse a, b tai c.`
2. **Virheellinen siirto (`/siirto`):** Aloita peli, tarkista nykyinen pistetilanne ja lähetä `siirto=x`. Varmista, että vastaus on HTTP `400`, sivulla näkyy virheilmoitus `Virheellinen siirto! Sallitut siirrot ovat k, p ja s.` ja pistetilanne säilyy muuttumattomana.

### F. Tekniset ja visuaaliset tarkistukset
- Tarkista selaimen konsoliloki (Playwright MCP:n konsoliviestit) ja varmista, ettei testauksen aikana ole syntynyt JavaScript-virheitä tai odottamattomia verkkovirheitä (4xx/5xx normaalikäytössä; kohdan E tarkoituksellisia `400`-vastauksia lukuun ottamatta).
- Arvioi käyttöliittymän luettavuus ja asettelu (elementit eivät mene päällekkäin, painikkeet ja tekstit näkyvät selkeästi).
- Ota tarvittaessa kuvakaappaus keskeisestä näkymästä tai mahdollisesta virhetilanteesta raportointia varten.

## 3. Sovelluksen sulkeminen ja siivous

1. Testaa lopuksi etusivun `Sulje sovellus` -painike (jos käynnistit palvelimen itse tätä testiä varten):
   - Varmista, että näkyviin tulee `Sovellus suljettu` / `Pelipalvelin on pysäytetty`.
2. Varmista aina testauksen päätteeksi, ettei taustalle jää käyntiin ylimääräistä itse käynnistettyä palvelinprosessia, ja sulje tarvittaessa selainistunto.

## 4. Tulosten raportointi

Esitä testauksen päätteeksi tiivis ja selkeä raportti suomeksi seuraavalla rakenteella:

- **Yhteenveto:** Menikö käyttöliittymätestaus läpi vai löytyikö ongelmia.
- **Testatut skenaariot:** Lista testatuista pelimuodoista ja toiminnoista (tila OK / Virhe sekä pelattujen pelien lopputulokset).
- **Konsoli- ja verkkovirheet:** Havaittiinko virheitä vai oliko loki puhdas.
- **Löydetyt ongelmat tai parannusehdotukset:** Jos vikoja löytyi, kuvaa tarkasti toistovaiheet, odotettu toiminta ja havaittu toiminta.
