
## Miten tekoälyn käyttösi muuttui kurssin aikana?
Sain enemmän kontrollia tekoälyni käyttöön. Tai ehkä yleisesti ottaen tekoälyn käyttöni ei juuri muuttunut, mutta pikemminkin ohjelmistotuotanto tekoälyllä. Aiemmin en juurikaan tehnyt softakehitystä (tekoälyllä tai ilman), muutamaa vibetettyä yritystä lukuunottamatta.
Kurssin opeilla pystyin saamaan agentit kuriin (ainakin enemmiltä osin). Sain myös paljon lisää uskallusta tekoälyn käyttöön. Eräällä tavalla näen agenttisen kehityksen nyt uutena abrahoinnin tasona, korkeampana ohjelmointikielenä. Kielen tulee edelleen olla tarkkaa, mutta se pystyy nopeuttamaan hallittua ohjelmistokehitystä huomattavasti.
Käytin aiemmin myös lähinnä yksinomaan frontier-malleja joka ongelman ratkaisemiseksi. Nyt olen voinut tuoda myös tähän tehokkuutta ja käyttää hieman pienempää kielimallia, selvästi pienemmällä reasoningillä koodin tuottamisessa.

## Missä tekoäly auttoi eniten, ja missä siitä oli haittaa?
Kielimallit ovat parhaimmillaan hyvällä harnessilla kuin kirurgin veitsiä, mutta täyttä leikkaussalia ne eivät mielestäni pysty korvaamaan. Eli käytännössä devaaja on operoiva kirurgi ja kielimalli skalpelli ja ehkä assistentti. Lähtökohtaisesti myös vibetetty koodi on mielestäni aiempaa enemmän nykyään koodia, mitä ei olisi koskaan pitänyt tuottaa. Tästä puhuu karua kieltään esimerkiksi tänään kuulemani uutinen siitä, että tekoälyllä on tehty 300,000 Roblox-peliä! Käsittämätön määrä koodia, mitä ei olisi ikinä pitänyt generoida.
Erityisesti pienemmät kielimallit tuottivat välillä myös täysin toimivaa, mutta ainakin allekirjoittaneelle mahdottoman vaikealukuista koodia. Vain tuurilla sellaista voisi ylläpitää. Tuohon kun miettii päälle vaikkapa 10 kierrosta "fix my shit chat", niin soppa on valmis.

## Mitkä kurssilla opituista ohjelmistotuotannon käytänteistä ovat mielestäsi tärkeimpiä agentteja käytettäessä?
Versiohallinta ja testaus.
Nähdäkseni kurinalainen versiohallinta myös tukee kirurgina toimimista, kun joudut itse miettimään mihin viilto tulisi tehdä. Ilman kurinalaista versiohallintaa lopputuloksena olisi lähes varmuudella silvottu ruumis käyttökelvottomaksi sotketussa salissa. Paljon olisi kyllä tehty, mutta paljon olisi pitänyt jättää tekemättä.
Testit myös ovat erittäin tärkeässä roolissa. Tässä tekoäly generoi mielestäni erittäin hyviä testejä, joskin osa niistä on myös turhia. Välttämättä "turha testaus" ei heti koidu ongelmiksi, mutta mitä käy kun codebase laajenee merkittävästi ja kypsyy vaikkapa pari vuotta?

## Minkälaiset pelisäännöt tekoälyn käytölle sopisit miniprojektisi tiimin kanssa, tai tulevassa työpaikassasi?
Artesaanikoodauksen aika on ohi, oli asiasta mitä mieltä tahansa. On kuitenkin ymmärrettävä koodia mitä commitoi. Ehkä säännöt voisivat ainakin sisältää seuraavat seikat:
- Ymmärrä committisi sisältämä koodi, olet vastuussa siitä.
- Jos commitit tai PR:t ovat niin suuria, ettet itse jaksaisi sitä lukea ajatuksella läpi, tee hallitumpia/pienempiä committeja/PR:iä.
- Jos teet pienen muutoksen koodiin, tee se käsin.
- Käytä sopivaa kielimallia, jotta koodisi on mahdollisimman laadukasta, mutta kuitenkin kestävästi kehitettyä.
- Ihminen lukee PR:n läpi.
- Mieti ja kysy, voisiko tämän koodin kirjoittaa yksinkertaisemmin? Mahdollisimman paljon != mahdollisimman hyvä.
- Hidasta, ajattele, kysy, ymmärrä.
- Just because you can, doesn't always mean you should.

## Miten tekoälyn käyttö vaikutti siihen, kuinka paljon keskustelitte koodista ja ratkaisuista tiimin kanssa?
Vaikea antaa tähän vastausta, kun en tiedä miten olisimme keskustellut koodista ilman tekoälyä. Voisin kuitenkin kuvitella, että keskustelua koodista ja sen teknisistä seikoista olisi ollut merkittävästi enemmän, jos kaikilla ei olisi ollut kotona uupumatonta senior developer mentoria.
Keskustelu pysyi ehkä enemmän korkeammalla tasolla yleisesti ottaen tiimin kesken. Ohjelman koodi kuitenkin oli lopulta sen verran kevyttä ja helppolukuista, että jokainen jäsen pysyi ainakin keskustelun tasolla hyvin kärryillä teknisestä toteutuksesta. Keskustelu oli siis lähinnä arkkitehtuurista ja käytännön (/käyttäjä) läheistä.

