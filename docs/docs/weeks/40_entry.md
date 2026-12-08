# 40: Luento 6, algoritmi: Linear Regression, data: Suorituskykymittarit, tehtävä: Auton hinta

## Lineaarisen regressiomallin toimintaperiaate

Toisin kuin luokittelualgoritmit (kuten k-NN ja päätöspuu), lineaarinen regressio ennustaa jatkuvia lukuja sovittamalla dataan virheen minimoivan suoran tai tason. [^Sourander_kMeans]

Yhden muuttujan malli on `y = mx + b` ja useamman muuttujan malli matriisimuodossa `ŷ = Xw` (missä matriisiin `X` on lisätty ykkössarake vakiotermiä varten). Mallin virhettä mitataan todellisen ja ennustetun arvon erotuksella eli jäännöksellä (`y - ŷ`). Pienimmän neliösumman menetelmässä (least squares) pyritään minimoimaan jäännösten neliöiden keskiarvo (MSE), mikä rankaisee suuria virheitä pieniä enemmän. [^Sourander_kMeans]

## Logistinen regressio

Nimestään huolimatta logistinen regressio on luokittelualgoritmi. Se syöttää lineaarisen ennusteen (`Xw`) sigmoid-funktiolle `σ(z) = 1 / (1 + e⁻ᶻ)`, joka muuntaa tuloksen todennäköisyydeksi välille 0–1. Virhe lasketaan ristientropialla (log loss) ja painot päivitetään gradientilla `Xᵀ(ŷ - y) / m`. Käytännössä kyseessä on yhden neuronin neuroverkko. [^Sourander_kMeans]

## Suorituskykymittarit

Regressiomallin tarkkuutta arvioidaan jatkuville arvoille tarkoitetuilla mittareilla: [^Sourander_kMeans]

| Mittari | Laskenta | Tulkinta |
|---|---|---|
| MAE | `\|y - ŷ\|` keskiarvo | Keskimääräinen virhe alkuperäisessä yksikössä |
| MedAE | `\|y - ŷ\|` mediaani | Tyypillinen virhe, sietää hyvin poikkeavia arvoja |
| MSE | `(y - ŷ)²` keskiarvo | Neliöity virhe, vaikea tulkita suoraan |
| RMSE | `√MSE` | Virhe alkuperäisessä yksikössä, korostaa suuria virheitä |
| R² | `1 - SSE / SST` | Selitysaste (1 = täydellinen, 0 = keskiarvoennuste) |

[^Sklearn_Metrics]

Jos RMSE on selvästi suurempi kuin MAE, mallilla on yksittäisiä suuria virheitä. MAE ei myöskään huomioi virheen suhteellisuutta suhteessa kohteen arvoon. [^Inria_Metrics] (Luokittelutehtävissä, kuten kyberviha-tehtävässä, käytetään sen sijaan tarkkuutta, precisionia, recallia ja F1-arvoa. [^Sklearn_Metrics])

Arvioinnin perusperiaatteita ovat baseline (keskiarvoa ennustava vertailumalli), erillisen testijoukon käyttö sekä ristiinvalidointi, jolla vähennetään yksittäisen datajaon sattumanvaraisuutta.

## Tehtävän toteutus

Tavoitteena oli ennustaa auton suositushinta (`MSRP`) aiemmasta datasetistä [^suhasmaddali] käyttäen scikit-learnin `Pipeline`- ja `ColumnTransformer`-luokkia.

Vaiheet: 

1. Datan tutkiminen
2. Esikäsittely Pipelinellä
3. Jako koulutus-/testijoukkoon
4. Baseline ja regressio
5. Arviointi ja ristiinvalidointi
6. Kertoimien ja virheiden analyysi
7. Oma normaaliyhtälö- ja GD-toteutus

### Data ja esikäsittely

Alkuperäisestä 11 914 rivistä poistettiin 715 kaksoiskappaletta ennen datan jakoa datavuodon estämiseksi. Hinnan jakauma on voimakkaasti oikealle vino (valtaosa alle 50 000 $, kalleimmat yli miljoonan). Lisäksi poistin 748 vuosien 1990–2000 autoa, joiden hinta oli tasan 2000 $, sillä kyseessä on selvä paikkamerkkiarvo (`DROP_PLACEHOLDER_PRICES`).

![hinta_jakauma](../images/auton_hinta/hinta_jakauma.png)

Koko esikäsittely kapseloitiin `Pipeline`-olioon, jotta skaalaus ja puuttuvien arvojen täyttö opitaan vain koulutusdatasta:

```py
def build_pipeline():
    numeric_steps = Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ])
    categorical_steps = Pipeline([
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(
            handle_unknown="infrequent_if_exist",
            min_frequency=20,
            sparse_output=False,
        )),
    ])
    preprocess = ColumnTransformer([
        ("num", numeric_steps, NUMERIC),
        ("cat", categorical_steps, CATEGORICAL),
    ])
    return Pipeline([
        ("slugify", SlugifyColumns()),
        ("preprocess", preprocess),
        ("model", LinearRegression()),
    ])
```

Mukana oli 7 numeerista ja 6 kategorista piirrettä. Liian moniarvoinen `Model` ja monikategoriainen `Market Category` jätettiin pois ja alle 20 kertaa esiintyvät kategoriat yhdistettiin ylisovittumisen estämiseksi.

### Hinnan logaritmi ja tulokset

Hintojen suhteellisen kasvun ja vinon jakauman vuoksi kokeilin myös hinnan logaritmin (`log(1 + MSRP)`) ennustamista `TransformedTargetRegressor`-luokalla. [^Inria_Metrics] Tulokset 80/20-jaon testijoukossa (dollareina):

| Malli | MAE ($) | MedAE ($) | RMSE ($) | R² |
|---|---|---|---|---|
| Baseline (keskiarvo) | 26 578 | 16 754 | 51 072 | 0,00 |
| Linear Regression | 14 281 | 9 737 | 23 557 | 0,79 |
| Linear Regression (log-hinta) | 10 850 | 5 518 | 24 861 | 0,76 |

Molemmat mallit voittavat baselinen selvästi. Log-malli pienentää tyypillistä virhettä (MAE/MedAE), mutta sen RMSE ja R² ovat hieman heikommat yksittäisten kalliiden autojen suurten ennustevirheiden vuoksi.

### Ristiinvalidointi

Viisiosaisessa ristiinvalidoinnissa (`KFold`) data piti sekoittaa (`shuffle=True`), koska se on järjestetty automerkin mukaan.

| Malli | R² keskiarvo | R² min | R² max | MAE keskiarvo ($) |
|---|---|---|---|---|
| Linear Regression | 0,66 | 0,56 | 0,79 | 14 139 |
| Linear Regression (log-hinta) | 0,63 | 0,52 | 0,76 | 11 300 |

R²-arvon suuri vaihtelu johtuu muutamasta äärimmäisen kalliista autosta, joiden sijoittuminen eri osiin vaikuttaa tulokseen paljon. Alkuperäisen testijoukon 0,79 osui vaihteluvälin yläpäähän.

### Virheet ja kertoimet

![ennuste_vs_todellinen](../images/auton_hinta/ennuste_vs_todellinen.png)

Suurimmat virheet osuvat luksusautoihin (esim. Maybach 62 ja Rolls-Royce Dawn), joiden brändiarvoa pelkät tekniset tiedot eivät tavoita. Log-mallissa kerroin `w` vastaa yhden keskihajonnan muutoksella hintakerrointa `exp(w)`. Suurimmat numeeriset nostajat olivat mallivuosi (+51 %), hevosvoimat (+22 %) ja ovien määrä (+15 %) ja merkeistä Rolls-Royce, Ferrari sekä Bentley.

![gradient_descent_virhe](../images/auton_hinta/gradient_descent_virhe.png)


## Yhteenveto

- Mallit ja mittarit: Lineaariset mallit voittivat baselinen selvästi (testi-R² 0,76–0,79), mutta ristiinvalidointi paljasti ääriarvojen aiheuttaman vaihtelun (R² 0,52–0,79). Log-muunnos paransi mediaani- ja keskivirhettä (MAE/MedAE), kun taas suora malli pärjäsi paremmin poikkeamia painottavilla mittareilla (RMSE/R²).
- Esikäsittely: `Pipeline` esti datavuodon ja teki ristiinvalidoinnista luotettavan. Datan siivous vaikutti lopputulokseen enemmän kuin mallin hienosäätö.
- Optimointi: Normaaliyhtälö, Gradient Descent ja valmis kirjasto tuottavat saman lopputuloksen standardoidulla datalla, kunhan GD:n oppimisnopeus on sopiva.

## Lähteet

[^Sourander_kMeans]: Sourander, J. (2024). Koneoppimisen perusteet -verkkomateriaali. Kajaanin Ammattikorkeakoulu Oy.
[^Sklearn_Metrics]: [Scikit-learn: Metrics and scoring: quantifying the quality of predictions](https://scikit-learn.org/stable/modules/model_evaluation.html)
[^Inria_Metrics]: [Inria Scikit-learn MOOC: Regression metrics](https://inria.github.io/scikit-learn-mooc/python_scripts/metrics_regression.html)
[^suhasmaddali]: [Suhas Maddali (2023): Car Prices Prediction (GitHub)](https://github.com/suhasmaddali/Car-Prices-Prediction)