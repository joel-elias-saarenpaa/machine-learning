# 37: Luento 3, algoritmi: Puut, data: Skaalaus, tehtävä: Automaattivaiheet

> [Automaattivaiheet-tehtävänanto](https://sourander.github.io/ml-perusteet/algoritmit/puut/tehtavat/)

## Päätöspuu-algoritmi ja binärripuu-tietorakenne

Päätöspuu on ohjattu luokittelualgoritmi, mitä käytetään mm. luokitteluun sekä regressioon. Tämä algoritmi toimii binääripuu-tietorakenteen avulla ja sen tavoite on ennusta/luokitella data mahdollisimman tarkasti jakamalla se haaroihin annettujen ominaisuuksien perusteella. Tässä koneoppimisalgoritmin haasteena on valita paras ominaisuus, mikä määrittää seuraavan parhaan haaran jokaisen haaran kohdalla. [^Sourander_Intuitio] 

Binääripuu koostuu aina kahteen haarautuvista solmuista (eng. "node"), alkaen yhdestä juurisolmusta (eng. "root node"). Tämä tietorakenne mahdollistaa päättelyn, missä sarja vastauksia kaksiosaisiin kysymyksiin johtaa yhteen päätökseen/loppusolmuun (eng. "leaf node"). Tällä tavalla voidaan ennustaa lopputulos tietyllä syötteellä. Koska päätöspuu on binäärinen, jokainen päätös johtaa jäljellä olevan datasetin puolittamiseen. [^Sourander_Intuitio] [^IBM_DecisionTree]

## Ennustamisen tarkkuus

Koneoppimisen tarkoitus on luoda yleistetty malli, mikä pystyy tekemään epädeterministisiä päätelmiä/ennustuksia datan pohjalta, toisin kuin tavalliset deterministiset tietokonealgoritmit, mitkä ovat verrattavissa puhtaisiin kartoitettuihin funktioihin. [^IBM_Overfitting] [^Sourander_Metsä]

Jos mallia kouluttaa samalla datalla liikaa tai data on liian monimutkaista, mallin on vaikea oppia tekemään ennustuksia myöhemmin erilaisen datan avulla. [^IBM_Overfitting] Otetaan esimerkiksi puu, minkä haarat ovat yksityiskohtaisia/syviä ja jokainen lehti käsittelee luokan yhdelle asiakkaalle ja tämän ostotottumukselle. Vaikka lehtiä olisi monta, malli ei osaisi ennustaa uusia asiakkaita, sillä malli ei ole tarpeeksi yleistetty. Jos puu olisi vähemmän yksityiskohtaisempi/ei niin syvä, voitaisiin yleistää esim. jos tulot ylittävät 3000€ ja asiakas on yli 30v, on todennäköistä että asiakas ostaa. Mallin näkökulmasta "overfitting" on kuin opiskelisi koulukirjan tehtävät ulkoa, mutta ei myöhemmin osaa soveltaa niitä kokeessa.

Kontrastisesti aliennustaminen/"Underfitting" on tilanne, missä malli ei opi tarpeeksi annetun datan avulla. [^IBM_Overfitting] Tämä tarkoittaa sitä, että malli ei pysty löytämään datassa toistuvia kaavoja. Jos aikaisemmassa malli olisi liian matala, esim. jos luokitellaan pelkästään kaikki 30v asiakkaat ostajiksi, olisi vaikea ennustaa ketkä näistä 30v-asiakkaista oikeasti olisivat valmiita maksamaan.

Tavoitteena on kultainen keskitie, missä malli oppii yleiset kaavat, eikä tartu yksityiskohtiin liikaa. Tämä voidaan saavuttaa esimerkiksi seuraavilla tavoilla: 1) datasetin suurentaminen, 2) tärkeimpien syöteominaisuuksien (eng. "feature") valinta, 3) ominaisuuksien vähentämisellä mallin ollessa liian monimutkainen 4) "metsä"/"ensemble"-menetelmät, kuten "boosting" tai "bagging" [^Sourander_Metsä]. [^IBM_Overfitting]

## Halkaisumenetelmät 

On olemasssa erilaisia halkaisumenetelmiä parhaan vastauksen/luokan saavuttamiseksi ja nämä perustuvat entropiaan, sekä informaatioteoriaan. Entropia on termi, mitä käytetään epävarmuuden mittana ja tyypillisesti sen numeerinen arvo on väliltä 0-1. [^IBM_DecisionTree]


Jos kaikki otokset datasetissä ovat samaa luokkaa, entropyn arvo on nolla. Vastaavaisesti jos tasan puolet otoksista ovat yhdenluokkaisia ja toinen puolisko toisenluokkaisia, entropy-arvo on yksi. Tällöin parhaimman ominaisuuden valitsemista ja puun jakamista varten on käytettävä ominaisuutta, millä on pienin entropy-arvo. [^Sourander_Intuitio] [^IBM_DecisionTree]


[^Sourander_Intuitio]: Sourander, J. (2024). Koneoppimisen perusteet -verkkomateriaali. Kajaanin Ammattikorkeakoulu Oy. https://sourander.github.io/ml-perusteet/algoritmit/puut/intuitio/
[^Sourander_Metsä]: Sourander, J. (2024). Koneoppimisen perusteet -verkkomateriaali. Kajaanin Ammattikorkeakoulu Oy. https://sourander.github.io/ml-perusteet/algoritmit/puut/metsa/#aanestys
[^IBM_DecisionTree]: IBM (2025). What is a decision tree? https://www.ibm.com/think/topics/decision-trees
[^IBM_Overfitting]: IBM (2025). What is overfitting? https://www.ibm.com/think/topics/overfitting
