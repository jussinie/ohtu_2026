---
description: 'Katselmoi koko projektin koodi osan 4 suunnitteluperiaatteiden, testien ja tietoturvan näkökulmasta'
agent: 'agent'
---

Katselmoi koko tämän projektin koodi ja raportoi löydökset alla olevien ohjeiden mukaisesti.

## Työskentelytapa (noudata tarkasti)

1. **Koko projekti, ei git diffiä:** Katselmointi kohdistuu koko projektiin. Älä rajaa tarkastelua `git diff`-muutoksiin tai viimeisimpiin committeihin.
2. **Luetteloi ja lue kaikki tiedostot:** Muodosta ensin luettelo projektin kaikista lähdekoodi- ja testitiedostoista (kaikki tiedostot hakemistoissa `src/` ja `tests/`, mukaan lukien `.py`-, `.html`-, `.css`- ja `.robot`-tiedostot, sekä `pyproject.toml`). Käy jokainen tiedosto läpi lukemalla se kokonaisuudessaan ennen raportin kirjoittamista.
3. **Tee työ itse:** Suorita koko katselmointi itse. Älä delegoi katselmointia tai sen osia aliagentille (subagent).
4. **Älä muokkaa tiedostoja:** Katselmointi on pelkästään luku- ja raportointitehtävä. Älä muuta, luo tai poista yhtään tiedostoa katselmoinnin aikana.

## Tarkasteltavat näkökulmat

Arvioi koodikanta perusteellisesti seuraavista kolmesta näkökulmasta:

### 1. Osan 4 suunnitteluperiaatteet
- Toisteisuus (DRY / copy-paste) koodissa, templateissa ja testeissä.
- Turhat riippuvuudet ja kytkentä (esim. riippuvuudet konkreettisiin toteutusluokkiin rajapintojen tai tehtaan sijaan).
- Koheesio ja yksittäisen vastuun periaate (SRP) luokka- ja metoditasolla.
- Kapselointi, selkeys, nimeäminen ja yksinkertaisuus (KISS / YAGNI).

### 2. Testien kattavuus ja laatu
- Mitä toiminnallisuuksia ja pelimoodeja testit kattavat, ja mitkä tapaukset (esim. reunatapaukset, yksikkötestit, CLI, virhetilanteet, muistavan tekoälyn käyttäytyminen) jäävät testaamatta.
- Testien laatu, luettavuus, toisteisuus, ylläpidettävyys ja luotettavuus (esim. riippumattomuus, ajoitukset, selkeät assertoinnit).

### 3. Tietoturva
- Onko web-sovellus käynnistetty `debug=True`-asetuksella tai muuten vaarallisilla kehitysasetuksilla.
- Onko koodissa kovakoodattuja salaisuuksia (esim. `secret_key`, salasanat, API-avaimet).
- Validoidaanko kaikki käyttäjän syötteet kunnolla palvelinpuolella.
- Muut web-tietoturvariskit (esim. XSS, CSRF, istuntojen ja palvelimen muistin hallinta, prosessin sammutusreitin suojaus).

## Raportin muoto

Esitä raportti selkeästi seuraavalla rakenteella:

- Käsittele **jokainen kolmesta näkökulmasta omassa osiossaan** (`## 1. Osan 4 suunnitteluperiaatteet`, `## 2. Testien kattavuus ja laatu`, `## 3. Tietoturva`).
- Jos jostain näkökulmasta ei löydy huomautettavaa, kerro se selkeästi ja **perustele miksi**.
- Ilmoita **jokaisesta löydöksestä**:
  - **Tiedosto ja rivit** (esim. `src/app.py:42-50`)
  - **Ongelman kuvaus**
  - **Konkreettinen korjausehdotus**
- Lisää raportin loppuun osio `## Läpikäydyt tiedostot`, jossa **luetellaan kaikki katselmoinnin aikana läpikäydyt tiedostot**.
