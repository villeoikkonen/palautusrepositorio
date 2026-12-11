## Osasiko agentti käyttää oman palvelimesi työkaluja oikein?
Kyllä ja ei. Koska käytin opencodea projektin kansiossa, se näki kansion koodin, jota MCPkin käyttää. Agentti osasi siis ilman MCP-serveriä hakea samat tiedot suorittamalla koodin itse. Vasta agenttia kovistelemalla se suostui hakemaan tietoja MCP-serverin kautta. Tätä ennen uudelleen yrittäessä agentti hyvin näppärästi luki kontekstistaan tiedot...

## Miten docstringit vaikuttivat agentin toimintaan?
Agentti kyllä osasi käyttää MCP-serveriä, mutta koska se näki suoraan koodin projektikansiossa, se käytti MCP-serveriä ainoastaan kun sitä erityisesti kannusti tekemään näin.

## Mitä riskejä liittyisi palvelimeen, joka voisi myös muuttaa dataa, tai joka hakisi dataa epäluotettavista lähteistä?
Jos palvelin voisi suoraan muuttaa dataa, voisi agentti halutessaan rellestää datan mihin muotoon haluaa. Käyttäjä voisi myös injektoida omaa dataansa agentin avulla MCP-palvelimelle.
Agentti ei voi mitenkään tietää onko data luotettavaa, vaan agentti oletuksena luottaa haettuun dataan. Jos MCP-palvelin antaa totuutena esimerkiksi tässä tapauksessa sen tiedon, että Detroitin kovin maalitykki kaudella 25 oli M. Luukkainen 420 maalilla, ei agentti tätä tietoa kyseenalaistaisi.

