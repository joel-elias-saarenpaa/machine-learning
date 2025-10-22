# 36: data: Datasetti (ei ML-luentoa, eikä tehtävää) TÄTÄ MERKINTÄÄ EI OLE PAKKO TEHDÄ



Datan esiintymismuodot





Miten algorimit operoivat datalla








- Esikäsittely
  - Puhdistaminen
  - Skaalaaminen
  - Muuttujien valinta
  - ...

- Kokoelma dataa
- Taulukkomuoto (strukturoitu)
- Tietokannat
- Sarakkeet ovat muuttujia
- Rivit ovat havaintoja
- Usein ihminen jakaa datan selittäviin selitettäviin muuttujiin
Koneoppimismalli oppii yhteyden selitettävien muuttujien ja selittävien välillä
Selitettävä muuttuja on se jota yritetään ennustaa
Selittävät muuttujat ovat niitä minkä avulla mallia opetetaan tekemään ennusteita

Esimerkiksi)
Selittävät muttujat:
- Opiskelutunnit
- Läksyjen palautus %
- Läsnäoloprosentti %
Selitettävä muuttuja:
- Arvosana



- Data voi puuttua (se voi myös auttaa ennustamaan selitettäviä muuttujia)
https://scikit-learn.org/stable/modules/impute.html
https://lightgbm.readthedocs.io/en/latest/Advanced-Topics.html#handling-missing-values




- Data voi olla osittain strukturoitua (HTML web scraping)
- Data voi olla epästrukturoitu 
https://www.ibm.com/think/topics/structured-vs-unstructured-data




- Data käsitellään vektoreina ja matriiseina

- Vektoroidut operaatiot ovat tehokkaampia kiun silmukat (https://stackoverflow.com/questions/35091979/why-is-vectorization-faster-in-general-than-loops)
Vektorioperaatiot ovat SIMD käskyjä
Modernit CPUt voi suorittaa noin 4 operaatiota per kellosykli
Parallellismi





- X  edustaa matriiseja ja  y  edustaa vektoria
- numpy-kirjasto

- y = Xw (matriisikerronta), voi tehdä numpy kirjastolla

y: ennustevektori, mallin ennusteet
X: syöte/ominaisuusmatriisi
w: mallin painovektori (parametrit mitä halutaan oppia)

Mallintaa lineaarista riippuvuutta syötteiden X ja mallin parametrien w välillä

- Lineaarinen regressio: y = Xw
- Logistinen regressio: z = Xw ... sigmoidifunktio...
- Lineaarinen luokittelu
- Neuraaliverkot z = Xw + b , missä b on bias
- Pääkomponenttianalayysi



