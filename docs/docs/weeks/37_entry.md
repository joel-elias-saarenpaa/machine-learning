# 37: Luento 3, algoritmi: Puut, data: Skaalaus, tehtävä: Automaattivaiheet

> [Automaattivaiheet-tehtävänanto](https://sourander.github.io/ml-perusteet/algoritmit/puut/tehtavat/)

## Päätöspuu-algoritmi ja binärripuu-tietorakenne

Päätöspuu on ohjattu luokittelualgoritmi, mitä käytetään mm. luokitteluun sekä regressioon. Tämä algoritmi toimii binääripuu-tietorakenteen avulla ja sen tavoite on ennustaa/luokitella data mahdollisimman tarkasti jakamalla se haaroihin annettujen ominaisuuksien perusteella. Tämän koneoppimisalgoritmin tavoitteena on valita paras ominaisuus, mikä määrittää seuraavan parhaan haaran aina jokaisen haaran kohdalla. [^Sourander_Intuitio] 

Binääripuu koostuu aina kahteen haarautuvista solmuista (eng. "node"), alkaen yhdestä juurisolmusta (eng. "root node"). Tämä tietorakenne mahdollistaa päättelyn, missä sarja vastauksia kaksiosaisiin kysymyksiin johtaa yhteen päätökseen/loppusolmuun (eng. "leaf node"). Tällä tavalla voidaan ennustaa lopputulos tietyllä syötteellä. Koska päätöspuu on binäärinen, jokainen päätös johtaa jäljellä olevan datasetin puolittamiseen ja on siksi suhteellisen tehokas algoritmi. [^Sourander_Intuitio] [^IBM_DecisionTree]

## Ennustamisen tarkkuus

Koneoppimisen tarkoitus on luoda yleistetty malli, mikä pystyy tekemään epädeterministisiä päätelmiä/ennustuksia datan pohjalta, toisin kuin tavalliset deterministiset tietokonealgoritmit, mitkä ovat verrattavissa puhtaisiin kartoitettuihin funktioihin. [^IBM_Overfitting] [^Sourander_Metsä]

Jos mallia kouluttaa samalla datalla liikaa tai data on liian monimutkaista, mallin on vaikea oppia tekemään ennustuksia myöhemmin erilaisen datan avulla. [^IBM_Overfitting] Otetaan esimerkiksi puu, minkä haarat ovat yksityiskohtaisia/syviä ja jokainen lehti käsittelee luokan yhdelle asiakkaalle ja tämän ostotottumukselle. Vaikka lehtiä olisi monta, malli ei osaisi ennustaa uusia asiakkaita, sillä malli ei ole tarpeeksi yleistetty. Jos puu olisi vähemmän yksityiskohtaisempi/ei niin syvä, voitaisiin yleistää. Esimerkiksi jos tulot ylittävät 3000€ ja asiakas on yli 30-vuotias, on todennäköistä, että asiakas ostaa. Mallin näkökulmasta "overfitting" on kuin opiskelisi koulukirjan tehtävät ulkoa, mutta ei myöhemmin osaa soveltaa niitä kokeessa.

Kontrastisesti aliennustaminen/"Underfitting" on tilanne, missä malli ei opi tarpeeksi annetun datan avulla. [^IBM_Overfitting] Tämä tarkoittaa sitä, että malli ei pysty löytämään datassa toistuvia kaavoja. Jos aikaisemmassa puu olisi liian matala, esimerkiksi jos luokiteltaisiin ainoastaan kaikki 30-vuotiaat asiakkaat ostajiksi, olisi vaikea ennustaa ketkä näistä 30-vuotiaista-asiakkaista oikeasti olisivat valmiita maksamaan.

Tavoitteena on kultainen keskitie, missä malli oppii yleiset kaavat, eikä tartu yksityiskohtiin liikaa. Tämä voidaan saavuttaa esimerkiksi seuraavilla tavoilla: 1) datasetin suurentaminen, 2) tärkeimpien syöteominaisuuksien (eng. "feature") valinta, 3) ominaisuuksien vähentämisellä mallin ollessa liian monimutkainen 4) "metsä"/"ensemble"-menetelmät, kuten "boosting" tai "bagging" [^Sourander_Metsä]. [^IBM_Overfitting]

## Entropia

On olemasssa erilaisia halkaisumenetelmiä parhaan vastauksen/luokan saavuttamiseksi ja nämä perustuvat entropiaan, sekä informaatioteoriaan. Entropia on termi, mitä käytetään epävarmuuden mittana ja tyypillisesti sen numeerinen arvo on väliltä 0-1. [^IBM_DecisionTree]

Jos kaikki otokset datasetissä ovat samaa luokkaa, Entropia-arvo on nolla. Vastaavaisesti jos tasan puolet otoksista ovat yhdenluokkaisia ja toinen puolisko toisenluokkaisia, Entropia-arvo on yksi. Tällöin parhaimman ominaisuuden valitsemista ja puun jakamista varten on käytettävä ominaisuutta, millä on pienin Entropia-arvo. [^Sourander_Intuitio] [^IBM_DecisionTree]

## Automaattivaiheet-tehtävä

Tehtävän tavoite oli kouluttaa malli, mikä hyödynsi päätöspuu-algoritmia tutkiakseen mitkä ominaisuudet ovat tyypillisiä automaattivaihteisilla autoilla. Käytin tehtävässä Suhas Maddalin "Car Prices Prediction"-datasettiä. [^suhasmaddali] Toteutin tehtävän Jupyter-ympäristössä.

"Random Forest"-mallilla huomattavasti isoin tekijä oli "MSRP", mutta vastaava "XGBoost"-malli löysi auton koon vaikuttavammaksi piirteeksi.



Toteutus koostui useasta vaiheesta, aloittaen datataulukon (eng. "Data Frame") alustamisesta. 

![import](../images/automaattivaiheet/import.jpg)
![preprocess](../images/automaattivaiheet/preprocess.jpg)

Koska datasetissä on paljon uniikkeja arvoja, ylisovittamiselle on suuri riski. Tämän takia harvemmin esiintyvät kategoriat ovat karsittu pois. Tein karsinnan käyttämällä Scikit-learn -kirjaston "OneHotEncoder"-funktiota, mikä myös muunsi kategoriset muuttujat numeerisiksi myöhemmin käytetyille Scikit-learn -kirjaston funktioille.

![features](../images/automaattivaiheet/feature_selection.jpg)

Seuraavaksi mallit koulutettiin jakamalla data-aineisto testi-, sekä koulutusjoukkoihin. Yhteensä kolme mallia koulutettiin Päätöspuu, "Random Forest", sekä "XGBoost"-algoritmeilla.

![train_test_split](../images/automaattivaiheet/train_test_split.jpg)
![train_models](../images/automaattivaiheet/train_models.jpg)

Lopulta suoritettiin evaluointi. Tämän lisäksi data visualisoitiin kuvilla ja tekstillä, missä näkyy muun muassa mallien tarkkuus, visualisaatio päätöspuusta, yleisimmät ominaisuudet, kuvan MSRP-jakaumasta ajoneuvon tyypin mukaan, sekä SHAP-kartoituksen.

![evaluation](../images/automaattivaiheet/evaluation.jpg)
![evaluation_decision_tree](../images/automaattivaiheet/evaluation_decision_tree.jpg)
![evaluation_randomforest](../images/automaattivaiheet/evaluation_random_forest.jpg)
![evaluation_xgboost](../images/automaattivaiheet/evaluation_xgboost.jpg)
![visualization](../images/automaattivaiheet/visualization.jpg)
![decision_tree](../images/automaattivaiheet/decision_tree.jpg)
![top_10_features_randomforest](../images/automaattivaiheet/top_10_features_randomforest.jpg)
![top_10_features_xgboost](../images/automaattivaiheet/top_10_features_xgboost.jpg)
![msrp_distribution](../images/automaattivaiheet/msrp_distribution.jpg)
![shap](../images/automaattivaiheet/shap.jpg)

Lopuksi voidaan nähdä muuttujan "MSRP", eli valmistajan suositteleman vähittäishinnan olevan merkittävin tekijä automaattisen auton luokittelussa. Tämä on loogista, sillä on tyypillistä, että modernimmat automaattivaihteiset autot ovat manuaalivaihteisia kalliimpia. Tämän ansioista voidaan todeta, että mallit ovat oppineet yleistämään oikein.




[^Sourander_Intuitio]: Sourander, J. (2024). Koneoppimisen perusteet -verkkomateriaali. Kajaanin Ammattikorkeakoulu Oy. https://sourander.github.io/ml-perusteet/algoritmit/puut/intuitio/
[^Sourander_Metsä]: Sourander, J. (2024). Koneoppimisen perusteet -verkkomateriaali. Kajaanin Ammattikorkeakoulu Oy. https://sourander.github.io/ml-perusteet/algoritmit/puut/metsa/#aanestys
[^IBM_DecisionTree]: IBM (2025). What is a decision tree? https://www.ibm.com/think/topics/decision-trees
[^IBM_Overfitting]: IBM (2025). What is overfitting? https://www.ibm.com/think/topics/overfitting
[^suhasmaddali]: Suhas Maddali. (2023). Car Prices Prediction. GitHub. https://github.com/suhasmaddali/Car-Prices-Prediction/tree/main
