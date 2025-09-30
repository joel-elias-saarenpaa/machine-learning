# 35: Kurssin aloitus 27.8.2025 - ML (Luento 1)

## Tekoäly, datatieteet ja koneoppiminen

Kaikki koneoppiminen on tekoälyä, mutta kaikki tekoäly ei ole koneoppimista. Koneoppiminen on siis tekoälyn alaluokka, mitä ei pidä sekoittaa tekoälyn muihin alaluokkiin, kuten generatiiviseen tekoälyyn (eng. "generative AI"/"genAI) tai yleiseen tekoälyyn (eng. "artifical general intelligence"/"AGI"). Koneoppimista on esimerkiksi ChatGPT, mikä on generatiivinen kielimalli (eng. "large language model"/"LLM"), eikä todellinen "AGI". [^IBM_ML] [^ChatGPT] 

Kuten moni tekoälyn alaluokka, myös tämä on sidoksissa datatieteiden kanssa. Datatieteissä on keskeistä datan kerääminen, analysointi ja sen hyödyntäminen työn automatisointia varten. [^IBM_ML]

## Miten koneoppiminen eroaa muista tekoälyistä?

Koneoppista voidaan käsitellä kokoelmana algoritmejä, millä voidaan automatiosida datatieteiden alueita, kuten datan keräämistä. Toisin kuin ihmismäinen "AGI"-tekoäly, näitä algoritmejä käytetään kohdistetusti vain tiettyihin tehtäviin. [^IBM_ML]

Koneoppimisessa puhutaan malleista, mitä voidaan kouluttaa. Nämä mallit oppivat ennustamaan koulutusdatan pohjalta asioita, mihin ne eivät ole ennen törmänneet. Tätä voidaan hyödyntää päätösten teossa systeemeissä, mitkä eivät ole deterministisiä. [^Determinism] Esimerkiksi videopelissä "Minecraft", maailma voidaan luoda mallin pohjalta, mikä on oppinut tekemään orgaanisia ympäristöjä, sen sijaan että sellaista ympäristöä yrittettäisiin simuloida proseduraalisella algoritmillä. [^IBM_ML] [^MC_WorldGen]

Koneoppimisen algoritmit ovat matemaattisia ja perustuvat numeeristen datapisteiden käsittelyyn. Algoritmit ovat funktiomaisia, eli ne kartoittavat syötteen tiettyyn lopputulokseen. Halutun lopputuloksen saamiseksi, algoritmien tuloksia voidaan muovata tietyillä parametreillä, kuten painoarvolla, mikä prioritisoi tiettyä syötettä. [^IBM_ML]

## Datan käsittely

Kaikki data ei ole numeerista ja se joudutaan muuntamaan numeeriseen muotoon, jotta funktiomaiset algoritmit voivat sitä hyödyntää. Tämä esiprosessointivaihe tunnetaan englanniksi nimellä "Feature engineering" ja tämän vaiheen voi automatisoida. [^IBM_ML] [^FeatureEngineering] 

## Koneoppimisen sovelluksia 

Algoritmit voidaan jakaa alaluokkiin: ohjattu oppiminen (eng. "supervised learning"), ei-ohjattu oppiminen (eng. "unsupervised learning"), sekä vahvistusoppiminen (eng. "reinforcement learning"/"RL"). [^IBM_ML]

Ohjatussa oppimisessa tarkoitus on ennustaa oikea lopputulos funktiomaisesti. Tätä voidaan hyödyntää esimerkiksi kuvan tunnistamisessa. Näitä algoritmejä ovat esimerkiksi: "Naive Bayes", "Linear regression", "Nonlinear regression", "Logistic regression", "Polynomial regression", "Support vector Machine (SVM)", "K-nearest neighbor" ja "Random forest". [^IBM_SupervisedLearning]

Ei-ohjatussa oppimisessa datapisteitä analysoidaan ja niistä yritetään löytää toistuvia kaavoja. Näitä voidaan käyttää esimerkiksi marketointiin, missä käyttäjän ostoprofiilin pohjalta tiettyjä tuotteita suositellaan enemmän. Datan ryhmittely on yksi datankeräystekniikka, missä yritetään tunnistaa samanlaisuuksia datan välillä. Yksi tällainen tekniikka on "K-means clustering". [^IBM_UnsupervisedLearning]

Vahvistusoppimisessa malli reagoi ympäristöönsä ja vaistonomaisesti valitsee toimintoja saadakseen mahdollisimmat hyvän loppupisteytyksen. Tällaista mallia kouluttaessa, tietyt lopputulokset ympäristössä toimiessa saattavat antaa enemmän tai vähemmän pisteitä. Tällaista mallia voisivat hyödyntää esimerkiksi "Mario Kart"-pelien agentit, mitkä oppivat pysymään radalla ja saavuttamaan maalin optimaalisesti. [^RL_KartRacing]


[^IBM_ML]: IBM (2025). What is machine learning? https://www.ibm.com/think/topics/machine-learning
[^ChatGPT]: Wikipedia contributors (2025). ChatGPT. https://en.wikipedia.org/wiki/ChatGPT (ei itse tekoäly, vaan sen Wikipedia-sivu)
[^Determinism]: Wikipedia contributors (2025). Determinism. https://en.wikipedia.org/wiki/Determinism
[^MC_WorldGen]: Minecraft Wiki (2025). World generation. https://minecraft.fandom.com/wiki/World_generation
[^Procedural]: Wikipedia contributors (2025). Procedural programming. https://en.wikipedia.org/wiki/Procedural_programming
[^FeatureEngineering]: Wikipedia contributors (2025). Feature engineering. https://en.wikipedia.org/wiki/Feature_engineering
[^IBM_SupervisedLearning]: IBM (2025). Supervised learning. https://www.ibm.com/think/topics/supervised-learning
[^IBM_UnsupervisedLearning]: IBM (2025). Unsupervised learning. https://www.ibm.com/think/topics/unsupervised-learning
[^RL_KartRacing]: Schuchmann, S. (2024). Kart Racing Game with Machine Learning in Unity3D. https://github.com/Sebastian-Schuchmann/Kart-Racing-Game-with-Machine-Learning-in-Unity3D
[^Sourander_ML]: Sourander, J. (2024). Koneoppimisen perusteet -verkkomateriaali. Kajaanin Ammattikorkeakoulu Oy. https://sourander.github.io/ml-perusteet/koneoppiminen/yleista/#maaritelmia
