# 38: Luento 4, algoritmi: k-NN, data: Autot, tehtävä: Elbow-menetelmä

> [k-NN-tehtävänanto](https://sourander.github.io/ml-perusteet/algoritmit/distance/knn/)

## k-NN algoritmin yksinkertaisuus ja toimintaperiaate

k-Nearest Neighbors (k-NN) on yksi yksinkertaisimmista koneoppimisalgoritmeista. Toisin kuin Naive Bayes tai päätöspuut, k-NN ei varsinaisesti "kouluta" mallia perinteisessä mielessä. Algoritmi tallentaa vain kaikki koulutusdatan pisteet muistiin ja käyttää niitä myöhemmin ennustuksia tehdessään. Tästä syystä k-NN:ää kutsutaan "laiskaksi oppijaksi" (lazy learner), sillä kaikki laskenta tapahtuu vasta ennustushetkellä. [^IBM_kNN]

Algoritmin toimii seuraavasti. Kun uusi datapiste tulee luokiteltavaksi, algoritmi laskee etäisyyden kaikkiin koulutusdatan pisteisiin euklidisen etäisyyden kaavalla. Tämän jälkeen k lähintä pistettä valitaan, ja enemmistön perusteella uudelle pisteelle annetaan luokka. Jos esimerkiksi k=3 ja kaksi kolmesta lähimmästä pisteestä kuuluvat luokkaan A, uusi piste luokitellaan luokkaan A. [^IBM_kNN]

k määrittää siis, kuinka monta lähintä naapuria otetaan huomioon päätöksenteossa. Pienemmät k-arvot tekevät mallista herkemmän yksittäisille datapisteille, mikä voi johtaa ylisovittamiseen. Suuremmat k-arvot taas tekevät päätösrajasta tasaisemman, mutta voivat aiheuttaa aliennustamista. Sopivan k:n löytäminen on siten keskeinen osa k-NN:n käyttöä.

## Ulottuvuuksien lisääntymisen ongelma

k-NN algoritmin perusoletus on, että samankaltaiset pisteet sijaitsevat lähellä toisiaan. Tämä toimii erinomaisesti matalaulotteisissa avaruuksissa, mutta korkeaulotteisissa avaruuksissa tilanne muuttuu rajusti. Kun ulottuvuuksien määrä kasvaa, datapisteet alkavat levitä avaruuteen yhä laajemmalle ja pisteiden väliset etäisyydet kasvavat eksponentiaalisesti. [^IBM_kNN]

Tämä tarkoittaa käytännössä, että korkeaulotteisessa avaruudessa lähimmätkin naapurit voivat olla hyvinkin kaukana toisistaan. Jos esimerkiksi yksikkökuutiossa haluamme löytää 10 lähintä naapuria tuhannesta pisteestä, 2-ulotteisessa avaruudessa tarvitsemme vain noin 10% avaruudesta. 10-ulotteisessa avaruudessa joutuisimme kuitenkin käyttämään lähes koko avaruuden löytääksemme saman määrän naapureita. Tätä ilmiötä kutsutaan dimensionaalisuuden kiroukseksi (curse of dimensionality). [^GeeksforGeeks_CoD]

Korkeaulotteisessa avaruudessa etäisyydet alkavat menettää merkitystään, sillä kaikki pisteet ovat suunnilleen yhtä kaukana toisistan. Tämä rikkoo k-NN:n perusoletuksen ja algoritmin suorituskyky heikkenee huomattavasti. Lisäksi laskennallinen vaativuus kasvaa, sillä etäisyyksien laskeminen monessa ulottuvuudessa on paljon hitaampaa.

## Tehtävän toteutus

Tehtävän tavoitteena oli ennustaa, että onko auto automaattivaihteinen. Toteutin Elbow-menetelmän, jossa testasin k-arvoja välillä 1-20 ja havainnollistin tarkkuuden muutoksen.

Aloitin tuomalla tarvittavat kirjastot ja lataamalla datan:

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv('data.csv')
df = df.dropna(subset=['Engine HP', 'Engine Cylinders'])
```

Seuraavaksi loin muuttujan, joka kertoo onko auto automaattivaihteinen:

```python
df['Is_Automatic'] = df['Transmission Type'].apply(lambda x: 1 if 'AUTOMATIC' in x.upper() else 0)
```

Valitsin ominaisuudet,sekä jaoin datan koulutus- ja testijoukoon:

```python
features = ['Year', 'Engine HP', 'Engine Cylinders', 'highway MPG', 'city mpg', 'Popularity']
X = df[features]
y = df['Is_Automatic']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

Data skaalattiin StandardScaler-funktiolla, koska algoritmi perustuu etäisyyksiin. Suuret arvot (kuten hevosvoimat) saisivat muuten liian suuren painoarvon verrattuna pienempiin arvoihin (kuten sylinterien määrä):

```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

Toteutin silmukan, joka kokeilee eri k-arvoja ja tallentaa niiden tarkkuudet:

```python
ks = range(1, 21)
accuracies = []

for k in ks:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train_scaled, y_train)
    y_pred = knn.predict(X_test_scaled)
    accuracies.append(accuracy_score(y_test, y_pred))
```

Lopuksi piirsin tulokset kuvaajaan:

```python
plt.figure(figsize=(10, 5))
plt.plot(ks, accuracies, marker='o')
plt.title('Elbow Method: k-arvon vaikutus tarkkuuteen')
plt.xlabel('k')
plt.ylabel('Accuracy')
plt.xticks(ks)
plt.grid(True)
plt.show()
```

![elbow_method](../images/knn/elbow_method.png)

Tuloksista näkyi, että paras k-arvo oli noin 5-7, jossa malli saavutti parhaan tasapainon ylisovittamisen ja aliennustamisen välillä. Liian pieni k (esim. 1) johti epävakaaseen malliin, joka oli herkkä häiriöille. Liian suuri k (esim. 20) taas tasoitti päätösrajoja liikaa.

[^IBM_kNN]: IBM (2025). What is the k-nearest neighbors algorithm? https://www.ibm.com/think/topics/knn
[^GeeksforGeeks_CoD]: GeeksforGeeks (2025). K-Nearest Neighbors and Curse of Dimensionality. https://www.geeksforgeeks.org/machine-learning/k-nearest-neighbors-and-curse-of-dimensionality/
