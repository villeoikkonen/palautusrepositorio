## Miten Playwright MCP -palvelimen käyttö sujui, ja löysikö agentti selaimella ongelmia?
Aluksi käyttöönotto ei onnistunut, koska kurssin ohjeet näyttävät opencodelle V1-syntaksin, joka ei toimi enää. Nykyisin käytössä on V2-syntaxi opencode.json:ssa, jonka itseasiassa opencode osasi itse muuttaa oikeaan muotoon pyynnöstä.
Tämän jälkeen MCP-palvelimen käyttö oli mutkatonta.
Agentti löysi seuraavan ongelman: Löydös: voittoon vaadittavaa kahden kierroksen eroa ei kerrota. Pelin sääntöteksti (src/templates/game.html#L79) sanoo, että peli päättyy, kun jompikumpi voittaa kolme kierrosta. Pelilogiikka (src/web_game.py#L15-L16) vaatii vähintään kolme voittoa ja kahden voiton eron (voittajan tarkistus (src/web_game.py#L32-L38)). Selaimessa peli jatkui tilanteessa 3–2 ja päättyi tilanteessa 3–5.

## Ottiko agentti skillsin käyttöön ilman erillistä pyyntöä? Miten kuvauksen sanamuoto vaikutti siihen?
Kyllä, promptasin tarkoituksella uudessa sessiossa "Toimiiko sovelluksen käyttöliittymä?" ja agentti osasi suoraan käyttää skilliä sen testaukseen. Skillin descriptionissa on suoraan ohjeistus käytännössä sanatarkkaan antamalleni promptille.

## Milloin käyttäisit skillsiä, milloin prompt-tiedostoa ja milloin ohjetiedostoa?
Skillsejä käyttäisin, jos huomaisin workflowssani olevan jotain sellaista, mitä promptaan samalla tavalla kerrasta toiseen. Prompt-tiedostoa käyttäisin kun haluaisin määritellä erityisen tarkasti jonkin spesifin tehtävän agentille.
