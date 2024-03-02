# National AI Student Challenge 2024 (Track 1)

For `profiling.py`, make sure that the version of pandas used is 2.0.3 as per [this issue](https://github.com/ydataai/ydata-profiling/issues/1527), or the correlation table will not appear.

## Models

### Current Models

For scikit-learn `vr`:

```python
mean_squared_error=1.136858836022136
mean_absolute_error=0.8928403700225959
r2_score=0.1924100318614298
```

For tensorflow `d3`:

```python
mean_squared_error=1.205319
mean_absolute_error=0.9054802
r2_score=0.14377797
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
rf = sklearn.ensemble.RandomForestClassifier(n_estimators=100, random_state=7740, n_jobs=-1)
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

The performance report for different models can be found in `./performance.xlsx`. The sheet named "sklearn-speed" contains scores for the different models and the different evidence columns fed into each model. This works similarly for the sheet named "tf-speed".

## References

[How to Improve Machine Learning Code Quality with Scikit-learn Pipeline and ColumnTransformer](https://www.freecodecamp.org/news/machine-learning-pipeline/)