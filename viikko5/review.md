- Mitä huomioita Copilot teki koodistasi?
Copilot ei tällä kertaa ehdottanut mitään muutoksia. Koska en saanut agenttia toimimaan repossa siitä syystä, että Github Pro on laitettu tauolle opiskelijatilauksesta, ajoin katselmoinnin suoraan VS Codesta Copilotia käyttäen. Kuvakaappaukset on liittetty merge requestin kommenttiin. Ajoin mielenkiinnosta analyysin Gemini 4 Neon -mallilla, joka teki huomattavasti tarkempaa työtä.  

- Olivatko ehdotetut muutokset hyviä
Kuten todettua, Copilot ei ehdottanut mitään muutoksia. Neon sen sijaan nosti kuusi eri kohtaa. Koodissa oli yksi bugi, kapselointi ja julkiset apufunktiot, jäljelle jääneet taikaluvut, metodien nimeämiskäytänteet, puuttuvat testit kustomoiduille pelaajanimille ja tyylin yhdenmukaistaminen. 

- Kuinka hyödylliseksi koit Copilotin tekemän katselmoinnin
Odotin jotakin korjauksia, koska olisin varmasti voinut jatkaa refaktorointia vielä pitemmälle. Neon -mallin antamat korjausehdotukset olivat kaikki valideja ja sellaisia, mitkä olisin voinut koodiin toteuttaa. 

- Huomasiko Copilot jotain, minkä olisit itse jättänyt huomaamatta? Entä jäikö siltä jotain oleellista huomaamatta?
Copilot ei huomannut mitään, mutta se saattoi johtua VS Coden kautta työskentelystä ja siitä, että en päässyt suorittamaan tehtävää täysin kuvatulla tavalla. Gemini 4 Neon nosti puutteet selkeästi pintaan. 

- Miltä Copilotin kommentit tuntuivat verrattuna siihen, että saman palautteen olisi antanut tiimikaveri? Mitä palautteen antamisessa kannattaa ottaa huomioon, kun katselmoijana on ihminen?
Copilot tuntui hyvin lakoniselta työkaverilta, tai sellaiselta kollegalta, jolla ei ole aikaa kunnon katselmointiin ("No fixes needed"). Tämä tunne vahvistui varsinkin sen jälkeen, kun käytin toista mallia tuon tuloksen validointiin. 
On hyvä muistaa, että kommentit näkyvät kaikille ja jos antaa palautetta koodin laadusta ihmiselle, pitäisi muistaa yleiset hyvät tavat palautteen antamisessa. Palaute olisi esimerkiksi tärkeää pitää koodissa, eikä käydä koodia kirjoittaneeseen henkilöön itseensä ja niin edelleen.
