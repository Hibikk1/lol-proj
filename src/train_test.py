import pandas as pd
import xgboost as xgb
from xgboost import XGBClassifier
import sklearn

df = pd.read_csv("/home/hibikk1/lol-learn/data/final1.csv")

x = df.drop("BWIN", axis=1)
y = df["BWIN"]

cutoff_point = int(len(df)*0.8)

x_train = x.iloc[:cutoff_point]
x_test = x.iloc[cutoff_point:]
y_train = y.iloc[:cutoff_point]
y_test = y.iloc[cutoff_point:]

model = XGBClassifier(
    n_estimators = 500,
    learning_rate = 0.1,
    max_depth = 6,
    objective = "binary:logistic",
    eval_metric = "logloss"
)