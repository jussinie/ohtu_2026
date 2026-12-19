**Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuit siitä?** 

- Agentti päätyi mielestäni erittäin toimivaan ratkaisuun. Varmistuin siitä katselmoimalla koodia itse, ajamalle testit ja testaamalla peliä itse pelaamalla. 

**Kuinka paljon jouduit ohjaamaan agenttia matkan varrella?**

- Agenttia ei tarvinnut juurikaan ohjata, sillä käytin tällä kertaa Gemini Neonia "High" -asetukella VS Coden Antigravity -laajennuksen kautta. 

**Kuinka hyviä agentin tekemät testit olivat?**

- Testit olivat päällisin puolin hyviä, mutta myös aukkoja löytyi erityisesti testien kattavuudessa. Esimerkiksi parannetun tekoälyn logiikkaa ei testattu. Mikäli ennustamislogiikka tai 10 siirron ikkuna olisivat rikki, testit menisivät silti läpi. Pelilogiikkaa ei myöskään yksikkötestattu.

**Onko agentin tekemä koodi ymmärrettävää, ja miten agentti muutti edellisessä tehtävässä tekemääsi koodia?**

- Koodi oli pääosin selkeää ja ymmärrettävää: vastuut oli jaettu siististi pelilogiikkaan, Flask-reitteihin ja HTML-templateihin, ja nimeäminen noudatti alkuperäisen koodin tyyliä. Ohjetiedoston ansiosta suurin osa edellisen tehtävän tiedostoista jäi koskemattomiksi.

**Oliko itse tehtävän muutoksen tekeminen helppoa?**

- Agenttia ohjaten muutosten teko oli helppoa. 

**Noudattiko agentti prompt-tiedoston ohjeita? Miten varmistit sen, ja pitikö prompt-tiedostoa muuttaa?**

- Prompt-tiedosto meni sekin kerralla maaliin. 

**Mitä katselmointi löysi, ja olivatko löydökset aiheellisia?**

- Suunnitteluperiaatteissa oli pieniä viilauksia, mutta ei mitään isompaa. Testien laatuun tuli enemmän kommenttia ja näitä käsiteltiinkin jo tuossa yllä. Katselmointi löysi useampia turvallisuusasioita (CSRF, permission-teemat pelin lopetuksessa), joista CSRF lisättiin. 

**Mitä uutta opit?**

- En ollut aiemmin käyttänyt katselmointiin omaa prompt-tiedostoa vaan tehnyt sen antamalla syötteen suoraan. Tiedoston luonti toi selvästi laadukkaamman ratkaisun.

