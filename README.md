# National AI Student Challenge 2024 (Track 1)

For `profiling.py`, make sure that the version of pandas used is 2.0.3 as per [this issue](https://github.com/ydataai/ydata-profiling/issues/1527), or the correlation table will not appear.

## Performance Report

### scikit-learn

#### Binary "Adopted"

##### "Incorrect" fur length

| Model | Parameters | Sensitivity | Specificity | Score |
| ----- | ---------- | ----------- | ----------- | ----- |
| knn | KNeighborsClassifier(n_neighbors=1, n_jobs=-1) | 0.7949255121042831 | 0.37132784958871917 | 0.6747249083027675 |
| dt | DecisionTreeClassifier(random_state=7740) | 0.7860800744878957 | 0.4218566392479436 | 0.6827275758586195 |
| rf | RandomForestClassifier(n_estimators=100, random_state=7740, n_jobs=-1) | 0.9138733705772812 | 0.3037602820211516 | 0.7407469156385462 |
| svc | SVC(random_state=7740, probability=True) | 0.9441340782122905 | 0.2591069330199765 | 0.7497499166388796 |
| lr | LogisticRegression(random_state=7740, n_jobs=-1) | 0.9203910614525139 | 0.3225616921269095 | 0.7507502500833612 |
| lrcv | LogisticRegressionCV(random_state=7740, n_jobs=-1, max_iter=1000) | 0.9180633147113594 | 0.3319623971797885 | 0.7517505835278426 |
| pcp | Perceptron(n_jobs=-1, random_state=7740) | 0.7502327746741154 | 0.490599294947121 | 0.6765588529509836 |
| rg | RidgeClassifier(random_state=7740) | 0.9294692737430168 | 0.2972972972972973 | 0.7500833611203734 |
| rgcv | RidgeClassifierCV() | 0.9338919925512105 | 0.2802585193889542 | 0.7484161387129044 |
| vc | VotingClassifier(estimators=[("lrcv", lrcv), ("svc", svc), ("rf", rf)], voting="soft", n_jobs=-1) | 0.9348230912476723 | 0.3072855464159812 | 0.7567522507502501 |

##### "Correct" fur length

| Model | Parameters | Sensitivity | Specificity | Score |
| ----- | ---------- | ----------- | ----------- | ----- |
| knn | KNeighborsClassifier(n_neighbors=1, n_jobs=-1) | 0.7958566108007449 | 0.3707403055229142 | 0.6752250750250083 |
| dt | DecisionTreeClassifier(random_state=7740) | 0.7751396648044693 | 0.43301997649823737 | 0.6780593531177059 |
| rf | RandomForestClassifier(n_estimators=100, random_state=7740, n_jobs=-1) | 0.910148975791434 | 0.30611045828437133 | 0.7387462487495832 |
| svc | SVC(random_state=7740, probability=True) | 0.943901303538175 | 0.2596944770857814 | 0.7497499166388796 |
| lr | LogisticRegression(random_state=7740, n_jobs=-1) | 0.9210893854748603 | 0.3207990599294947 | 0.7507502500833612 |
| lrcv | LogisticRegressionCV(random_state=7740, n_jobs=-1, max_iter=1000) | 0.9143389199255121 | 0.33431257344300824 | 0.7497499166388796 |
| pcp | Perceptron(n_jobs=-1, random_state=7740) | 0.9078212290502793 | 0.2808460634547591 | 0.7299099699899967 |
| rg | RidgeClassifier(random_state=7740) | 0.9299348230912476 | 0.2978848413631022 | 0.7505835278426142 |
| rgcv | RidgeClassifierCV() | 0.9348230912476723 | 0.2808460634547591 | 0.7492497499166388 |
| vc | VotingClassifier(estimators=[("lrcv", lrcv), ("svc", svc), ("rf", rf)], voting="soft", n_jobs=-1) | 0.9313314711359404 | 0.31139835487661577 | 0.7554184728242748 |

#### Multi-category "AdoptionSpeed"

| Model | Parameters | Score |
| ----- | ---------- | ----- |
| knn | KNeighborsClassifier(n_neighbors=1, n_jobs=-1) | 0.31060353451150385 |
| dt | DecisionTreeClassifier(random_state=7740) | 0.32360786928976326 |
| rf | RandomForestClassifier(n_estimators=100, random_state=7740, n_jobs=-1) | 0.38146048682894296 |
| svc | SVC(random_state=7740, probability=True) | 0.39179726575525176 |
| svcl | SVC(random_state=7740, probability=True, kernel="linear") | 0.37595865288429475 |
| svcp | SVC(random_state=7740, probability=True, kernel="poly") | 0.3994664888296099 |
| svcs | SVC(random_state=7740, probability=True, kernel="sigmoid") | 0.2969323107702568 |
| lr | LogisticRegression(random_state=7740, n_jobs=-1, max_iter=1000) | 0.3901300433477826 |
| lrcv | LogisticRegressionCV(random_state=7740, n_jobs=-1, max_iter=1000) | 0.3902967655885295 |
| pcp | Perceptron(n_jobs=-1, random_state=7740) | 0.29159719906635545 |
| rg | RidgeClassifier(random_state=7740) | 0.38779593197732576 |
| rgcv | RidgeClassifierCV() | 0.3907969323107703 |
| vc | VotingClassifier(estimators=[("knn", knn), ("rf", rf), ("lrcv", lrcv), ("svc", svc)], voting="soft", n_jobs=-1) | 0.33744581527175727 |

### tensorflow

The keras model I am using currently looks like this:

```python
tf.keras.models.Sequential([
    Dense(64, activation="relu"),
    Dense(64, activation="relu"),
    Dense(64, activation="relu"),
    Dropout(0.5),
    Dense(n_categories, activation="softmax"),
])
```

`n_categories` is the number of output categories. This variable can be toggled between `2` and `5` depending on whether you want to output binary data (for "Y" and "N" for the column "Adopted") or to output 5 categories of data (for 0, 1, 2, 3, 4 for "AdoptionSpeed"). In the `src.model.tf.create_model(type)` function used to create the model, the parameter `type` can be used to toggle between the 2 values of `n_categories`. If `type` is `"binary"`, `n_categories` will be `2` and if `type` is `"speed"`, `n_categories` will be `5`.

#### Binary "Adopted"

| Model | Loss | Accuracy |
| ----- | ---- | -------- |
| bec1 | 0.5688 | 0.7302 |
| bec2 | 0.5488 | 0.7312 |

#### Multi-category "AdoptionSpeed"

| Model | Loss | Accuracy |
| ----- | ---- | -------- |
| mec1 | 1.3968 | 0.3770 |
| mec2 | 1.4071 | 0.3636 |

## References

[How to Improve Machine Learning Code Quality with Scikit-learn Pipeline and ColumnTransformer](https://www.freecodecamp.org/news/machine-learning-pipeline/)