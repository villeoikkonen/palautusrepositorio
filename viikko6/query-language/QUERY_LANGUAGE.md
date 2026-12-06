# Kyselykieli

Ohjelma voi muodostaa pelaajamatcherin joko `QueryBuilder`-ketjulla tai
kyselykielisestä merkkijonosta `parse()`-funktiolla. Parseri palauttaa
matcher-olion, jota voi käyttää suoraan `Statistics.matches()`-metodissa.

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

## Syntaksi

Kysely koostuu yhdestä tai useammasta ehdosta. Ehdot yhdistetään sanoilla
`and` ja `or`, ja yksittäisen ehdon voi negaatiota käyttämällä aloittaa
sanalla `not`.

```text
kysely       := and-ryhmä ("or" and-ryhmä)*
and-ryhmä    := not-ehto ("and" not-ehto)*
not-ehto     := "not" not-ehto | ehto
ehto         := "team" "=" joukkue
              | attribuutti ">=" kokonaisluku
              | attribuutti "<" kokonaisluku
```

### Ehdot

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = XXX` | Pelaajan joukkue on `XXX`. | `team = NYR` |
| `attribuutti >= luku` | Attribuutin arvo on vähintään luku. | `goals >= 10` |
| `attribuutti < luku` | Attribuutin arvo on lukua pienempi. | `goals < 20` |

Numeroarvojen tulee olla nollaa suurempia tai yhtä suuria kokonaislukuja.
Attribuutin nimen on vastattava pelaajaolion attribuuttia, esimerkiksi
`goals`, `assists` tai laskennallinen `points`. Joukkueen nimi ja
attribuutti kirjoitetaan tunnisteina.

### Loogiset operaattorit ja etusija

Etusijajärjestys vahvimmasta heikoimpaan on `not`, `and`, `or`. Siksi
`and`-ehdot ryhmitellään ennen `or`-ehtoja. Sulkeita ei tueta.

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

Tämä vastaa seuraavaa ryhmittelyä:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

`not` negaa sitä seuraavan yksittäisen ehdon. Esimerkiksi
`not team = NYR and goals >= 10` tulkitaan näin:

```text
(not team = NYR) and (goals >= 10)
```

Toisen esimerkin voi ilmaista myös suoraan parserikutsuna:

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

## Jäsennyksen yleiskuva

Parseri käsittelee ensin `not`-operaattorit, kokoaa niiden tulokset `and`-
ryhmiksi ja yhdistää ryhmät lopuksi `or`-operaattorilla. Rekursiivisen
laskeutuvan jäsennyksen rakenne vastaa suoraan operaattorien etusijaa:

```mermaid
flowchart TD
    Q[parse / kysely] --> O[_parse_or]
    O --> A[_parse_and]
    A --> N[_parse_negation]
    N -->|not| N
    N --> C[_parse_condition]
    C --> T[team = joukkue]
    C --> G[attribuutti >= luku]
    C --> L[attribuutti < luku]
    A -->|and| N
    O -->|or| A
```

## Toteutuksen rakenne

`src/query_parser.py` sisältää julkisen `parse(query)`-funktion ja sisäisen
`_Parser`-jäsentimen. Parseri muuntaa ehdot QueryBuilder-kutsuiksi:

- `team = XXX` → `QueryBuilder().plays_in("XXX")`
- `attribuutti >= luku` → `QueryBuilder().has_at_least(luku, "attribuutti")`
- `attribuutti < luku` → `QueryBuilder().has_fewer_than(luku, "attribuutti")`
- `and` → `QueryBuilder.and_with(...)`
- `or` → `QueryBuilder.one_of(...)`
- `not` → `QueryBuilder.negate()`

QueryBuilder luo jo olemassa olevia `Builder`-matcher-olioita (`PlaysIn`,
`HasAtLeast`, `HasFewerThan`, `And`, `Or` ja `Not`). Parseri ei toteuta
matcherien pelaajakohtaista arviointilogiikkaa uudelleen. Valmis matcher
palautetaan `build()`-kutsulla, ja `Statistics.matches()` kutsuu sen
`test(player)`-metodia kullekin pelaajalle.

```mermaid
flowchart LR
    S["Kyselymerkkijono"] --> P["query_parser.parse"]
    P --> QB["QueryBuilder"]
    QB --> M["Builder-matcherit"]
    M -->|build| R["Matcher-olio"]
    R --> SM["Statistics.matches"]
    SM -->|test per player| F["Täsmäävät pelaajat"]
```

Virheellinen tai tyhjä kysely aiheuttaa `ValueError`-poikkeuksen. Jos
attribuutin nimi ei ole pelaajaoliolla, matcherien normaali attribuuttihaku
aiheuttaa arvioinnin yhteydessä `AttributeError`-poikkeuksen.

## Testit

Parserin yksikkötestit ovat tiedostossa `src/tests/test_query_parser.py`.
Ne tarkistavat ehtotyypit, loogiset operaattorit ja niiden etusijan,
`Statistics.matches()`-yhteensopivuuden sekä virheelliset kyselyt. Testit
voi ajaa projektin juuresta komennolla:

```sh
PYTHONPATH=src uv run python -m unittest discover -s src/tests -v
```
