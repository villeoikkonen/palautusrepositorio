## Miltä agentin ensimmäinen suunnitelma näytti, ja mitä siihen muutettiin?
Alkuperäinen promptini sisälsi pitkälti kaiken tarpeellisen tiedon esimerkkeineen tehtävänannosta, joten agentti Plan-modessa oneshottasi suunnitelman järkeväksi.
Annoin siten lisäpyynnön lisätä not-operaatio, joka ei sekään tuottanut agentille vaikeuksia.

## Noudattiko agentti suunnitelmaa toteutusvaiheessa?
Kyllä, toteutus vastasi yhtä pientä poikkeusta lukuunottamatta suunnitelmaa. Olin erikseen ohjeistanut, että lisäys ja sen testaukset ovat erilliset toteutukset ja valmista koodia ei saa muuttaa.
Agentti sanoi ehdolle "kyllä kyllä", mutta piti selkänsä takana sormet ristissä, koska nopean koodaushetken jälkeen myös index.py oli muutettu vastaamaan antamaani esimerkkiä. Huomasin tämän vasta myöhemmin, joten en päässyt torumaan agenttia heti virheen jälkeen, kuten kunnon agentwhispererin tulisi tehdä.

## Oliko agentin tuottama koodi ymmärrettävää ja rakenteeltaan selkeää?
Agentin tekemä koodi oli erittäin epäselvää ja vaikeasti ymmärrettävää. Se kyllä toimii, mutta koodin ymmärtämiseksi agentin piirtämät kaaviot ovat vähintäänkin vaatimus. Rehellisesti sanottuna en osaisi tehdä koodiin itse manuaalisesti muutoksia riikkomatta koko korttitaloa.

## Opitko tehtävässä jotain uutta?
Vaikka jokin toimii, ei se välttämättä ole pellin alla kovinkaan ymmärrettävää, vaikka käytetty ohjelmointikieli alkaakin olemaan jo lähes äidinkielen tasolla. Ehkä agentti on finetunettu piripäissään kirjoitetulla savolaisella koodilla.
Jälleen kerran kuitenkin hämmästytti agentin kirurgimainen tarkkuus ongelman ratkaisemisessa, kun ongelma oli määritelty riittävän tarkasti ja yksiselitteisesti. Ja kaikki tämä, vaikka käytössä tosiaan currechatin API:n kautta GPT-6 Luna, joka ei ole kaikista hienostunein malli. Ei edes lähellä. Ehkä lokaali Qwen 3.8 coder 27B voisi olla jopa parempi LM Studion API:n kautta? Näin voisi myös päästä takuuseen siitä, että koodi pysyy omassa hallussa.
