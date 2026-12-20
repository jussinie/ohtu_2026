# Kyselykieli

Kyselykielen avulla pelaajia voi suodattaa antamalla ehdot merkkijonona. `parse()` muuntaa merkkijonon matcher-olioksi, jonka voi antaa `Statistics.matches()`-metodille.

## Syntaksi

Kysely koostuu yhdestä tai useammasta ehdosta:

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = XXX` | Pelaajan joukkue on täsmälleen `XXX`. | `team = NYR` |
| `<attribuutti> >= <luku>` | Pelaajan attribuutti on vähintään annettu luku. | `goals >= 10` |
| `<attribuutti> < <luku>` | Pelaajan attribuutti on pienempi kuin annettu luku. | `goals < 20` |

Attribuutiksi annetaan `Player`-olion attribuutin nimi, kuten `goals`, `assists` tai laskettu `points`. Joukkueen nimi voi sisältää kirjaimia, numeroita, alaviivoja ja yhdysmerkkejä. Luku voi olla kokonaisluku, myös negatiivinen.

Ehtoja yhdistetään pienillä kirjaimilla kirjoitetuilla operaattoreilla:

- `not` seuraavan yksittäisen ehdon negaatio.
- `and` vaatii kaikkien ryhmän ehtojen täyttymistä.
- `or` riittää, kun jokin vaihtoehtoinen ryhmä täyttyy.

Operaattorien etusijajärjestys on `not`, sitten `and`, sitten `or`. Sulkeita ei tueta.

Esimerkiksi:

```text
team = NYR and goals >= 10 and goals < 20
```

valitsee NYR-joukkueen pelaajat, joilla on 10–19 maalia.

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

tarkoittaa loogisesti:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

Ilman sulkeita `and`-ehdot muodostavat aina ryhmän ennen `or`-yhdistämistä. Esimerkiksi `not goals >= 10 and team = NYR` tarkoittaa `not goals >= 10` **ja** `team = NYR`.

Virheellinen kysely tai muu kuin merkkijonomuotoinen syöte nostaa `ValueError`-virheen. Tuntematon attribuutti ei tule validoiduksi jäsennyksen aikana; se aiheuttaa virheen, jos matcher yrittää lukea kyseistä attribuuttia pelaajasta.

## Käyttö

```python
from player_reader import PlayerReader
from query_parser import parse
from statistics import Statistics

url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(url))

matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
for player in stats.matches(matcher):
    print(player)
```

Sama kysely on käytössä ohjelman käynnistyspisteessä `src/index.py`. `matches()` säilyttää lähdeaineiston järjestyksen; se ei lajittele osumia.

## Toteutuksen rakenne

`src/query_parser.py` käsittelee kyselyn ensin `or`-ryhminä ja jakaa jokaisen ryhmän `and`-ehdoiksi. Yksittäisestä ehdosta tunnistetaan joukkue- tai lukuehto sekä mahdollinen `not`. Parseri ei toteuta vertailu- tai loogista matcher-logiikkaa itse, vaan rakentaa ehdot `QueryBuilder`-rajapinnan kautta.

`QueryBuilder` palauttaa jokaisesta operaatiosta uuden builder-olion. Se käyttää olemassa olevia `PlaysIn`, `HasAtLeast`, `HasFewerThan`, `And`, `Or` ja `Not`-matchereita. `negate()` käärii nykyisen matcher-olion olemassa olevaan `Not`-matcheriin. Valmis matcher palautetaan `build()`-metodilla.

```mermaid
flowchart LR
    Q["Kyselymerkkijono"] --> P["parse()"]
    P --> O["Jaa or-ryhmiin"]
    O --> A["Jaa ryhmä and-ehtoihin"]
    A --> C["Tunnista ehto ja mahdollinen not"]
    C --> B["QueryBuilder"]
    B --> M["Matcher-oliot"]
    M --> S["Statistics.matches()"]
    S --> R["Osuvat pelaajat lähdeaineiston järjestyksessä"]
```

Seuraavan esimerkin looginen ryhmittely:

```mermaid
flowchart TB
    OR["or"]
    OR --> PHI["and"]
    OR --> EDM["and"]
    PHI --> P1["team = PHI"]
    PHI --> P2["assists >= 10"]
    PHI --> P3["goals < 10"]
    EDM --> E1["team = EDM"]
    EDM --> E2["points >= 50"]
```
