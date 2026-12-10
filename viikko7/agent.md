## Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuit siitä?
Käytin nyt testin vuoksi alussa parempaa kielimallia, eli GPT-6.2 Sol Medium reasoningillä. Erona GPT-6 Lunan koodiin Sol vaikuttaisi tekevän helppolukuisempaa koodia ja se otti huomioon myös muut palautusrepositoriossa olevat ratkaisut, eli koodi oli helppo tarkistaa silmäilemällä sitä, koska sen toteutus oli jo tuttua.
Testasin koodia myös UI:n kautta peliä pelaamalla.

## Kuinka paljon jouduit ohjaamaan agenttia matkan varrella?
Malli teki plan-modessa hyvän suunnitelman ja annoin sen suorittaa suunnitelman. Web-ui oli kerralla toimiva, eikä ensimmäiseen toimivaan versioon tarvinnut ohjausta alun suunnittelun lisäksi lainkaan.
Käytännössä siis promptit menivät näinkin yksinkertaisesti: Plan a simple web-ui for the program -> The plan looks good, build it -> Add robot framework tests for the web app. Make sure I can easily run the tests manually.

## Kuinka hyviä agentin tekemät testit olivat?
Testit olivat järkeviä testauskohteita ja yhtä testiä lukuunottamatta helppoja ymmärtää. Kun oikein otsaa rypisti lukiessa, niin myös tämän viimeisen testin pystyi ymmärtämään. Testikattavuus oli mielestäni järkevällä tasolla.

## Onko agentin tekemä koodi ymmärrettävää, ja miten agentti muutti edellisessä tehtävässä tekemääsi koodia?
Suurimpana erona GPT-6 Lunan ja GPT-6.2 Solin välillä oli mielestäni koodin luettavuus. Sol teki koodista merkittävästi järkevämpää ja helpommin ymmärrettävää. Toiminnallisuus molemmilla malleilla kuitenkin on ollut hyvää.
Agentti ei muuttanut alla olevaa koodia lainkaan, vaan "puukotti kylkeen" uudella koodilla, joka käytti vanhaa koodia hyväkseen. Eli kuten ohjeistettu.

## Oliko itse tehtävän muutoksen tekeminen helppoa?
Tein ehkä liian yksinkertaisen muutoksen, joka kohdistui lähinnä käyttöliittymään. Tämän teko oli hyvin yksinkertaista ja onnistui helposti.

## Noudattiko agentti prompt-tiedoston ohjeita? Miten varmistit sen, ja pitikö prompt-tiedostoa muuttaa?
Agentti noudatti prompt-tiedoston ohjeita. Varmistuin asiasta lukemalla raportin läpi ja kysymällä agentilta itseltään noudattiko se ohjeita. En joutunut muuttamaan prompt-tiedostoa.

## Mitä katselmointi löysi, ja olivatko löydökset aiheellisia?
Tein katselmoinnin Lunalla. Se löysi kaikenlaista... onhan mallit koulutettu löytämään edes jotain ja olemaan hyödyllisiä versus "looks good to me, itsehän sen tein ohjeittesi mukaan".
Luna olisi täyttänyt githubin testeillä ja testaillut sitä sun tätä, joka ei mielestäni ollut enää tarpeellista nykyisten testien lisäksi.
Myös tietoturvasta Luna löysi paljon huomautettavaa, jotka ovat sinäänsä hyvin hyödyllisiä, mutta tässä tapauksessa tarpeettomia. Jos ohjelmaa kehitettäisiin lisää, olisi nämä tietoturvaseikat tärkeä huomioida. (validointia, csrf, secret_key, sanakirjan kasvaminen rajatta)
Katselmointi löysi ohjelman parannetusta tekoälystä parannettavaa ja tein nämä muutokset.

## Mitä uutta opit?
En kokeillut ampua tykillä kärpästä, eli Astraa tässä "A/B -testissä" malleille. Lunan ja Solin välillä kuitenkin on mielestäni valtava ero. 6 Luna on huomattavasti herkempi sloppailemaan kaikkea ylimääräistä, kun 6.2 Sol keskittyy mielestäni tarkemmin olennaiseen ja tekee vain tarvittavat muutokset.
Opin myös, että nyt tehty katselmointiprompti on erinomainen karkeaan tietoturva-läpikäyntiin, jolloin saa poistettua koodista räikeimmät aukot helposti.
Seuraavaksi haluan kokeilla pystyykö Astra yhtään sen parempaan kuin Sol, kun tehtävät ovat lopulta "liian yksinkertaisia" niille. Jos pitäisi arvata, niin eroa ei ole samalla tavalla kuin vanha luna -> uusi sol.

