# National AI Student Challenge 2024 (Track 1)

## Personal Information

Name: Tan Yi Kai Renoir
Email: renoirtan2005@gmail.com

## Introduction

This is my submission for NAISC 2024's Track 1, where we are supposed to predict pet adoption rate and better understand adopter's preferences.

My project uses `seaborn` for data visualisation and `ydata-profiling` for a quick and easy way of obtaining multivariate data like correlation data. To predict the speed at which a pet is adopted, I have created 2 models using `scikit-learn` and `tensorflow`. More details on these models will be provided below.

## Directory Structure

This project assumes the following structure. There are 2 folders, `code` which is where the all of the code lives and is what is submitted, as well as `data` which contains the CSV files used for data analysis and training the models in `code`.


```
.
├── code
│   ├── breedfur.ipynb # Infer additional details on expected fur length
│   ├── cleanup.ipynb # Clean up pets_prepared.csv
│   ├── deepmodel.ipynb # Tensorflow model training
│   ├── description.ipynb # Infer additional details from the description of each pet
│   ├── dummy.ipynb # Test the models using dummy data
│   ├── eda.ipynb # Exploratory data analysis
│   ├── input_sk.ipynb # Test the scikit-learn model using one pet
│   ├── input_tf.ipynb # Test the tensorflow model using one pet
│   ├── model.ipynb # Scikit-learn model training
│   ├── performance.xlsx # Performance report
│   ├── profiling.py # Creates a profiling report using ydata-profiling
│   ├── README.md # Provides details of my project
│   ├── report.html # ydata-profiling report
│   ├── pyproject.toml # Dependency management
│   ├── poetry.lock # Dependency management
│   ├── requirements-ydata.txt # For ydata-profiling
│   ├── saved_model # All models used
│   ├── src # Utility modules used to develop this project
└── data
    ├── breed_labels.csv
    ├── color_labels.csv
    ├── dummy.csv
    ├── pets_clean.csv
    ├── pets_inferred.csv
    ├── pets_prepared.csv
    └── state_labels.csv
```

To setup the project, start by unzipping the Technical Assessment zip file:

```bash
unzip Technical-Assessment-Downloads.zip
cd "Technical Assessment"
```

If you run `tree -L 1` you should see something like this:

```
.
├── data
└── Data_Dictionary_Pets.pdf
```

Then, assuming that the uploaded zip file's name is "tan_yi_kai_renoir.zip", run:

```bash
mkdir code
cd code
unzip /path/to/tan_yi_kai_renoir.zip
```

This should create a folder called "code" in the folder "Technical Assessment". You should be able to see the 2 folders "code" and "data" right next to each other.

## Installation and Dependencies

My submission uses Python 3.11.7 and has not been validated to work with lower versions of Python. In addition, my submission was developed on Linux and might not work on other operating systems.

I also trained my models on an Nvidia GPU, so you may want to install the appropriate libraries for cuda.

cd into "code" to install dependencies.

```bash
pip install poetry
poetry config virtualenvs.in-project true
poetry install --no-root

# activate the virtual environment
poetry shell
```

Once this is done, a virtual environment will be created in the folder ".venv". You can direct VSCode to use this virtual environment to run the Jupyter notebooks.

### Running

Most entry points are actually just jupyter notebooks. To start a suitable jupyter server, you can run `run.sh`, after which, your browser should show a website where you can run all of the notebooks in this repo. You can refer to the [directory structure](#directory-structure) to what each of the notebooks do.

The notebooks allow you to tweak settings by modifying variables. Documentation for what each variable controls and their allowed values are detailed in the notebooks themselves.

Please follow the following sections as a guideline to running the clean up, exploratory data analysis and model training.

## Cleaning the Data

As the given data has many discrepancies, the given "data/pets_prepared.csv" file must be cleaned up first. This is done by "cleanup.ipynb". Run the cells in "cleanup.ipynb" and a file called "data/pets_clean.csv".

Then, copy "data/pets_clean.csv" to "data/pets_inferred.csv". This will allow additional Jupyter notebooks to infer more columns later on.

## Inferring

There are 2 notebooks that are used to infer more columns: "breedfur.ipynb" and "description.ipynb". "breedfur.ipynb" creates 2 additional columns, "ExpectedFurLength" and "ExpectedFurLengthName" while "description.ipynb" infers additional columns like "DescriptionLength", "DescriptionSentiment" and "DescriptionLanguage" that can be used for exploratory data analysis and training the model. These notebooks contain more documentation on their usage.

## Exploratory Data Analysis

After inferring data, you can now run "eda.ipynb" as well as "profiling.py".

"eda.ipynb" should contain graphs showing the distribution of pets within each criterion and the adoption rate for each category.

"profiling.py" uses `ydata-profiling` to generate a file called "report.html" that crucially has correlation and association data between variables. Some association and correlation data will be referred to in "eda.ipynb". However, since most association and correlation coefficients are weak, I will only refer to some of those coefficients if they are significant enough.

Most of the exploratory data analysis is done in `eda.ipynb`. However, the main gist is that there is very little correlation between most features and the speed at which a pet gets adopted or whether it gets adopted by day 100. Only sterilisation and age seem to have some correlation but it is still not very strong. To try and increase the amount of data the model has to work with, I created columns for expected fur length based on breed as well description metadata.

### ydata-profiling

ydata-profiling is not compatible with `pandas>=2.1` as per [this issue](https://github.com/ydataai/ydata-profiling/issues/1527). As a result, another virtual environment **must** be created to use ydata-profiling.

```bash
python -m venv venv-ydata
pip install -r requirements-ydata.txt

# activate the virtual environment
source venv-ydata/bin/activate
```

Once this has been setup, you can now generate the profiling report using the following command. This assumes that you have already run the 2 notebooks listed in [Inferring](#inferring).

```bash
python profiling.py
```

## Models

With respect to the project requirements, I could opt to either classify which adoption speed a pet would fall under or to use regression to figure out roughly what a pet's adoption speed would be. Classification would allow me to get a definite answer for a pet's adoption speed but is may be susceptible to the following scenario.

Let the probability distribution for a pet's adoption rate be the following:

```python
np.ndarray([[0.1 0.3 0.1 0.1 0.4]])
```

In this case, since index 4 has the highest probability, the model would predict that the pet does not get adopted. However, if we were to combine the cumulative probability of indices 0 to 3 (i.e. pet gets adopted), we get 0.6, which is higher than the probability that the pet is not adopted. The way to resolve this situation is not obvious and it would probably be better for the model to return a single number indicating the pet's adoption speed. This is where regression comes in. In regression, the model returns a continuous number corresponding to the pet's adoption speed. Although the resulting value is float, we can find the closest integer adoption speed to the value. For example, we can resolve a value of 2.6 to an adoption speed of 3.

Hence, there are 2 ways I can predict a pet's adoption speed, using a classifier or a regressor.

My submission currently has 6 models, stored under "saved_model". 3 of the models were created using scikit-learn while the other 3 were created using tensorflow. The scikit-learn models start with "skmodel" while the tensorflow models start with "tfmodel". As tensorflow did not have a satisfactory API for preprocessing data, I had to use scikit-learn to transform some of the evidence columns as well. The files for this preprocessing step have names which start with "skpre". Instructions on how to use them will be detailed later on.

To train the scikit-learn model, open the file called "model.ipynb" in the root of the project. For the tensorflow model, use the file "deepmodel.ipynb".

The scikit-learn models can be split into 3 types:

- "binary classifier" model, stored under "saved_model/skmodel.pkl"
- "speed classifier" model, stored under "saved_model/skmodel_speed.pkl"
- "speed regressor" model, stored under "saved_model/skmodel_regrs.pkl"

These models are loaded in the file "input_sk.ipynb" so that you can test them with different inputs.

The tensorflow models can also be split into those 3 types:

- "binary classifier" model, stored under "saved_model/tfmodel.keras"
- "speed classifier" model, stored under "saved_model/tfmodel_speed.pkl"
- "speed regressor" model, stored under "saved_model/tfmodel_regrs.pkl"

The tensorflow models have their corresponding preprocessing steps in a separate file:

- "saved_model/tfmodel.keras" has "saved_model/skpre.pkl"
- "saved_model/tfmodel_speed.keras" has "saved_model/skpre_speed.keras"
- "saved_model/tfmodel_regrs.keras" has "saved_model/skpre_regrs.keras"

The tensorflow models and their corresponding preprocessing steps are loaded in "input_tf.ipynb" as an example.

For testing purposes, you may use the tensorflow "speed regressor" model. If it cannot be run, you can fallback to the scikit-learn "speed regressor" model. See "input_tf.ipynb" and "input_sk.ipynb" for an example of how the models can be imported.

### Performance metrics

For classifier models, I am using accuracy as the metric. For tensorflow models, the loss is calculated using `categorical_crossentropy`.

For regressor models, mean squared error, mean absolute error and R2 score are used. Mean squared error is used as the loss.

Performance data can be found in `performance.xlsx`.

### Current Models

For scikit-learn speed regression, the `vr` model is used. It currently performs the best among the scikit-learn models, with a low MSE score and high R2 score.

```python
mean_squared_error=1.1368411885883494
mean_absolute_error=0.8928324335522365
r2_score=0.19242256806208902
```

`rf` (speed classification):

```python
accuracy=0.41080360120040016
```

`rf` (binary classification):

```python
sensitivity=0.938134810710988
specificity=0.31932773109243695
accuracy=0.7662554184728243
```

For tensorflow speed regression `d3r` is used:

```python
mean_squared_error=1.1999121
mean_absolute_error=0.905989
r2_score=0.14761895
```

`d3c` (speed classification):

```python
accuracy=0.3981
loss=1.3853
```

`d3c` (binary classification):

```python
accuracy=0.7556
loss=0.5542
```

### scikit-learn Classifiers

#### knn

```python
knn = sklearn.neighbors.KNeighborsClassifier(n_neighbors=1, n_jobs=-1)
```

#### dt

```python
dt = sklearn.tree.DecisionTreeClassifier(random_state=7740)
```

#### rf

```python
rf = sklearn.ensemble.RandomForestClassifier(n_estimators=50, random_state=7740, n_jobs=-1)
```

#### svc

```python
svc = sklearn.svm.SVC(random_state=7740, probability=True)
```

#### lr

```python
lr = sklearn.linear_model.LogisticRegression(random_state=7740, n_jobs=-1, max_iter=1000)
```

#### lrcv

```python
lrcv = sklearn.linear_model.LogisticRegressionCV(random_state=7740, n_jobs=-1, max_iter=1000)
```

#### pcp

```python
pcp = sklearn.linear_model.Perceptron(n_jobs=-1, random_state=7740)
```

#### rg

```python
rg = sklearn.linear_model.RidgeClassifier(random_state=7740)
```

#### rgcv

```python
rgcv = sklearn.linear_model.RidgeClassifierCV()
```

#### vc

```python
vc = sklearn.ensemble.VotingClassifier(
    estimators=[
        ("knn", knn),
        ("rf", rf),
        ("lrcv", lrcv),
        ("svc", svc)
    ],
    voting="soft",
    n_jobs=-1
)
```

### scikit-learn Regressors

#### lrrg

```python
lrrg = sklearn.linear_model.LinearRegression(n_jobs=-1)
```

#### dtrg

```python
dtrg = sklearn.tree.DecisionTreeRegressor(random_state=7740)
```

#### rfrg

```python
rfrg = sklearn.ensemble.RandomForestRegressor(n_estimators=100, random_state=7740, n_jobs=-1)
```

#### svr

```python
svr = sklearn.svm.SVR()
```

#### lsvr

```python
lsvr = sklearn.svm.LinearSVR(random_state=7740)
```

#### ridge

```python
ridge = sklearn.linear_model.Ridge(random_state=7740)
```

#### gbr

```python
gbr = sklearn.ensemble.GradientBoostingRegressor(n_estimators=100, random_state=7740)
```

#### vr

```python
vr = sklearn.ensemble.VotingRegressor(
    estimators=[
        ("lrrg", lrrg),
        ("svr", svr),
        ("gbr", gbr)
    ],
    n_jobs=-1
)
```

### tensorflow Classifier (d3c)

```python
model = tf.keras.models.Sequential([
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dropout(0.5),
    tf.keras.layers.Dense(n_categories, activation="softmax"),
])

model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)
```

### tensorflow Regressor (d3r)

```python
model = tf.keras.models.Sequential([
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dropout(0.5),
    tf.keras.layers.Dense(1),
])

model.compile(
    optimizer="adam",
    loss="mean_squared_error",
    metrics=["mean_squared_error"]
)
```

## Evidence Columns

The models are trained on different selections of columns. One selection contains only columns from the original csv file, while the other selections additionally contain combinations of inferred columns.

### BASE_EVIDENCE_COLS

All of these columns are found in the original dataset, plus some cleanup.

```python
BASE_EVIDENCE_COLS = {
    "Type",
    "AgeBins",
    "Breed1",
    "Gender",
    "Color1",
    "MaturitySize",
    "FurLength",
    "Vaccinated",
    "Dewormed",
    "Sterilized",
    "Health",
    "QuantityBins",
    "FeeBins",
    "State",
    "VideoAmtBins",
    "PhotoAmtBins",
    "BreedPure",
    "ColorAmt",
    "NameorNO",
}
```

### EFUR_EVIDENCE_COLS

Instead of "FurLength", this uses "ExpectedFurLength", which additionally considers the breed of the animal to determine actual fur length.

```python
EFUR_EVIDENCE_COLS = {
    "Type",
    "AgeBins",
    "Breed1",
    "Gender",
    "Color1",
    "MaturitySize",
    "ExpectedFurLength",
    "Vaccinated",
    "Dewormed",
    "Sterilized",
    "Health",
    "QuantityBins",
    "FeeBins",
    "State",
    "VideoAmtBins",
    "PhotoAmtBins",
    "BreedPure",
    "ColorAmt",
    "NameorNO",
}
```

### DESC_EVIDENCE_COLS

Adds details about the description, like "DescriptionLength", "DescriptionSentimentNorm" and "DescriptionLanguage".

```python
DESC_EVIDENCE_COLS = {
    "Type",
    "AgeBins",
    "Breed1",
    "Gender",
    "Color1",
    "MaturitySize",
    "FurLength",
    "Vaccinated",
    "Dewormed",
    "Sterilized",
    "Health",
    "QuantityBins",
    "FeeBins",
    "State",
    "VideoAmtBins",
    "PhotoAmtBins",
    "BreedPure",
    "ColorAmt",
    "NameorNO",
    "DescriptionLengthBins",
    "DescriptionSentimentNorm",
    "DescriptionLanguage"
}
```

### EFDC_EVIDENCE_COLS

Replaces "FurLength" with "ExpectedFurLength"

```python
EFDC_EVIDENCE_COLS = {
    "Type",
    "AgeBins",
    "Breed1",
    "Gender",
    "Color1",
    "MaturitySize",
    "ExpectedFurLength",
    "Vaccinated",
    "Dewormed",
    "Sterilized",
    "Health",
    "QuantityBins",
    "FeeBins",
    "State",
    "VideoAmtBins",
    "PhotoAmtBins",
    "BreedPure",
    "ColorAmt",
    "NameorNO",
    "DescriptionLengthBins",
    "DescriptionSentimentNorm",
    "DescriptionLanguage"
}
```

## Performance Report

The performance report for different models can be found in `./performance.xlsx`. The sheets with suffix "-class" are for the classifier models, and contain accuracy scores for the different models and different evidence columns used. For the sheets with suffix "-regrs", they are for the regressor models and contain mean squared error, mean absolute error and R2 score data for each model.

## Ethics

Given the low correlation and association between the different variables and a pet's adoption rate, as well as the low accuracy (around 40% for classifier models) and high error of the models (>1 MSE for regressors), the models should only be used to supplement other methods of determining pet adoption rates, such as by consulting experienced and/or trained staff.

Although the models have low accuracy, they could be used to determine which animal listings should be more prominently featured or promoted so that they can find a home quicker instead of never being adopted. However, the models should not be used to determine the order in which pets are listed on a page, but rather, listings of animals which were predicted to not be adopted can be interspersed with other listings so more awareness can be raised about them, hopefully increasing their chance of adoption.

## References

1. [How to Improve Machine Learning Code Quality with Scikit-learn Pipeline and ColumnTransformer](https://www.freecodecamp.org/news/machine-learning-pipeline/)
2. [How to Interpret Cramer's V (With Examples)](https://www.statology.org/interpret-cramers-v/)