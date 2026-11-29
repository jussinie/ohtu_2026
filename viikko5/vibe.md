- Päätyikö Copilot toimivaan ja hyvään ratkaisuun
Copilot rakensi simppelin käyttöliittymän, mikä toimi tarkoitukseen oikein hyvin. Se pysyi halutussa scopessa, eikä lisännyt ylimääräisiä asioita. Tässä ehkä auttoi melko seikkaperäinen speksi. 
Myös pylint-säännöt läpäistiin täysin pistein. 
- Miten varmistit, että ratkaisu toimii?
Varmistin ratkaisun toiminnan testaamalla työkalua käsin, sekä tietysti katsomalla, että testit menevät läpi ja että testikattavuus on riittävän korkealla tasolla. Luin koodin myös läpi, jotta viat eivät jäisi huomaamatta. 
- Tekikö agentti testit, ja olivatko ne hyviä?
Agentti teki testit kaikille päätoiminnallisuuksille. Toisaalta niissä oli toistoa POST-kutsujen osalta: niitä tehdään kaksi, mutta vain jälkimmäinen merkitsee. Olemattomaan varastoon ei myöskään kohdistunut mitään testejä. 
- Oliko koodi selkeää
Koodi oli pääosin selkeää: funktiot olivat lyhyitä ja niillä oli selkeät omat vastuunsa. Yksi selkeä miinus oli useampien reittien määrittely, mikä sekoitti, vaikka ei sinänsä vaikuta negatiivisesti ohjelman toimintaan. 
- Opitko jotain uutta Copilotin tekemää koodia lukiessasi
Yllä mainittuun koodin selkeyteen liittyen opin sen, että reitit olisi voinut määritellä tarkemmin, niin agentti ei olisi alkanut kirjoittaa useampia ihan vain varmuuden vuoksi. 
