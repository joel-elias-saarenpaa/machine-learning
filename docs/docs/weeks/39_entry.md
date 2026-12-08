# 39: Luento 5, k-Means, Tehtävä: Värikartta


## k-Means algoritmin toimintaperiaate

k-Means on klusterointialgoritmi, eli ohjaamaton koneoppimisalgoritmi. Toisin kuin k-NN, k-Means ei ole luokittelualgoritmi, eikä sen datassa ole valmiita luokkia, vaan sen täytyy jakaa havainnot ryhmiin (klustereihin) samankaltaisuuden perusteella. [^Sourander_kMeans]

Algoritmeja yhdistää kirjain k, mutta sen merkitys on erilainen. k-NN:ssä k tarkoittaa naapureiden määrää, kun taas k-Mean:issa k tarkoittaa klustereiden määrää. Molemmat algoritmit toimivat n-ulotteisessa avaruudessa ja käyttävät etäisyyksiä. Tämä tarkoittaa, että k-Mean:sin kohdalla pätee samat huomiot kuin k-NN:n kohdalla, esimerkiksi skaalauksen tärkeys. [^Sourander_kMeans]


## k-Means algoritmin koulutus

Koulutus on lähes yhtä yksinkertainen kuin k-NN ja se voidaan tiivistää seuraaviin vaiheisiin:
[^Sourander_kMeans]
1. Valitaan klustereiden määrä k.
2. Arvotaan satunnaisesti k kappaletta klusterikeskuksia avaruuteen.
3. Jokainen datapiste liitetään lähimpään klusterikeskukseen, missä etäisyys lasketaan tyypillisesti euklidisella etäisyydellä.
4. Lasketaan jokaiselle klusterille siihen kuuluvien pisteiden keskiarvo ja klusterikeskus siirretään tähän keskiarvoon.


## Muita huomioita k-Means algoritmista

- k täytyy päättää etukäteen. [^Sklearn_Clustering]
- Lopputulos riippuu satunnaisesta alustuksesta, joten eri ajokerrat voivat tuottaa eri tuloksen. [^Sklearn_Clustering]
- Algoritmi toimii parhaiten, kun klusterit ovat suunnilleen pallomaisia ja saman kokoisia. [^Sklearn_Clustering]
- On olemassa muita klusterointialgoritmeja, kuten DBSCAN [^Sklearn_Clustering]


## Tehtävän toteutus

Tehtävä: luodaan skripti, joka tekee kuvasta k värin värikartan. Jokainen kuvan pikseli on yksi havainto, ja k-Means ryhmittelee pikselit k klusteriin. Klusterin keskipiste on yksi värikartan väreistä.

Vaiheet:

1. Ladataan kuva
2. Suodatetaan pois liian tummat, vaaleat ja harmaat pikselit (luodaan maski)
3. Muunnetaan pikselit piirteiksi valitussa värimallissa (RGB, HSV tai LAB)
4. Ajetaan k-Means
5. Piirretään värikartta ja posterisoitu kuva
6. Vertaillaan värimalleja

### Kuva

Tehtävässä käytettiin seuraavaa kuvaa:

![task_kmeans_fruit](../images/varikartta/task_kmeans_fruit.jpg)

Kuva ladattiin OpenCV-kirjastolla. OpenCV palauttaa `imread`-funktiolla ladatut kuvat oletuksena kanavajärjestyksessä BGR (sininen, vihreä, punainen) [^OpenCV_Operations], mutta Matplotlib ja useimmat muut kirjastot olettavat RGB-järjestyksen. Jos kuva näytetään ilman muunnosta, punainen ja sininen vaihtavat paikkaa. [^Roboflow_ColorSpaces] Siksi kuva piti muuntaa RGB:ksi heti latauksen jälkeen `cv2.cvtColor`-funktiolla.

![bgr](../images/varikartta/bgr.png)


### Maski

Klustereita on vain rajallinen määrä ja jokainen klusteri on yksi väri värikartassa. Koska emme halua taustaa osaksi värimaailmaa, haluamme erotella mustan pois. Siksi pikselit, jotka ovat liian tummia tai haaleita (pieni saturaatio), jätetään pois ennen klusterointia.

```py
def make_mask(img, min_sat=0.25, min_val=0.15):
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV) # muunnetaan kuva hsv-muotoon
    s = hsv[..., 1] / 255 # otetaan saturaatio
    v = hsv[..., 2] / 255 # otetaan kirkkaus
    return (s >= min_sat) & (v >= min_val) # palautetaan "true", jos saturaatio ja kirkkaus ylittää halutun arvon
```

![maski](../images/varikartta/maski.png)

### Piirteet ja värimallit

k-Means perustuu etäisyyksiin, joten lopputulokseen vaikuttaa se, missä värimallissa kuva esitetään lukuina. OpenCV:n 8-bittisessä HSV-esityksessä Hue on välillä 0-179 eikä tyypillisesti käytetyllä 0-360. [^OpenCV_ColorConversions]

| Värimalli | Piirteet | Huomio |
|---|---|---|
| RGB | R, G, B | Yksinkertainen, mutta euklidinen etäisyys ei vastaa ihmisen käsitystä värien erosta [^Wikipedia_ColorDifference] |
| HSV | sin(H), cos(H), S, V | Hue on kulma, joten 0 ja 180 ovat sama punainen. Siksi se koodataan sinillä ja kosinilla [^Kud_Cyclical] |
| LAB | L, a, b | Suunniteltu vastaamaan ihmisen värinäköä, joten euklidinen etäisyys approksimoi koettua eroa. Ei kuitenkaan täysin tasainen [^Wikipedia_CIELAB] |

### Värikartta

Klusterikeskus on piirreavaruudessa (esim. HSV:n sin/cos-arvot), joten sitä ei voi suoraan näyttää värinä. Siksi **värikartan väri lasketaan klusteriin kuuluvien pikselien keskimääräisenä RGB-arvona**. Näin se toimii samalla tavalla kaikissa värimalleissa.

Värit järjestetään yleisimmästä harvinaisimpaan.

![paletti](../images/varikartta/paletti.png)

### Posterisoitu kuva

Jokainen pikseli korvataan sen lähimmän värikartan värin kanssa. Tässä käytetään kaikkia pikseleitä, myös maskattuja, jotta kuva pysyy kokonaisena.

![posteroitu](../images/varikartta/posteroitu.png)

### Värimallien vertailu

Kuva ajettiin eri värimalleilla "RGB", "HSV" ja "LAB":

![vertailu](../images/varikartta/vertailu.png)

### Eri k-arvot

Sama kuva eri määrillä värejä.

![eri_k-arvot](../images/varikartta/eri_k-arvot.png)

### Maskin vaikutus

Verrataan värikarttaa maskin kanssa ja ilman. Jos kuvassa on iso tumma tai harmaa tausta, ilman maskia se vie yhden klusterin.

![eri_k-arvot](../images/varikartta/maskin_vaikutus.png)

## Yhteenveto

Tehtävässä luotiin k-Means-algoritmilla kuvasta k värin värikartta, jossa jokainen pikseli oli yksi havainto ja jokainen klusterikeskus yksi värikartan väri.

Maski: Koska klustereiden määrä on kiinteä, tumma tausta olisi vienyt yhden klusterin pois kuvan varsinaisilta väreiltä. Maski, joka jätti pois tummat ja harmaat pikselit, esti tämän.

Värimalli: RGB on yksinkertaisin, mutta sen etäisyys ei vastaa ihmisen käsitystä värien erosta. HSV:ssä Hue piti koodata sinillä ja kosinilla sen syklisyyden vuoksi ja LAB approksimoi ihmisen värinäköä paremmin.

k:n valinta: Pieni k yhdistää erilaisia sävyjä samaan väriin ja suuri k jakaa saman värin useaan keskenään lähes samaan sävyyn.

Satunnaisuus: k-Means alustetaan satunnaisesti, joten tulos voi vaihdella ajokerrasta toiseen. Tehtävässä käytettiin kiinteää RANDOM_STATE-arvoa, jotta tulokset ovat toistettavia.

## Lähteet

[^Sourander_kMeans]: Sourander, J. (2024). Koneoppimisen perusteet -verkkomateriaali. Kajaanin Ammattikorkeakoulu Oy.
[^Sklearn_Clustering]: Scikit-learn. Clustering. https://scikit-learn.org/stable/modules/clustering.html
[^OpenCV_Operations]: OpenCV (2025). Operations with images. https://docs.opencv.org/5.0/tutorials/core/mat_operations.html
[^Roboflow_ColorSpaces]: Roboflow. OpenCV Color Spaces. https://roboflow.com/blog/opencv-color-spaces
[^OpenCV_ColorConversions]: OpenCV (2024). Color Space Conversions. https://docs.opencv.org/4.9.0/d8/d01/group__imgproc__color__conversions.html
[^Wikipedia_ColorDifference]: Wikipedia (2026). Color difference. https://en.wikipedia.org/wiki/Color_difference
[^Kud_Cyclical]: Kud, A. (2023). Why We Need Encoding Cyclical Features. Medium. https://medium.com/@axelazara6/why-we-need-encoding-cyclical-features-79ecc3531232
[^Wikipedia_CIELAB]: Wikipedia (2026). CIELAB color space. https://en.wikipedia.org/wiki/CIELAB_color_space