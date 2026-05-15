import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import LabelEncoder

tips = pd.read_csv(
    "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
)
print(tips.head())
print(tips.describe())

# encode the string columns so the regressor can use them
data = tips.copy()
for col in ["sex", "smoker", "day", "time"]:
    data[col] = LabelEncoder().fit_transform(data[col])

X = data.drop("tip", axis=1)
y = data["tip"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

reg = LinearRegression()
reg.fit(X_train, y_train)
preds = reg.predict(X_test)

print("RMSE:", np.sqrt(mean_squared_error(y_test, preds)))
print("R2:", r2_score(y_test, preds))

# sort by size of coefficient to see what drives tip amount
weights = pd.Series(np.abs(reg.coef_), index=X.columns).sort_values()
print(weights)

weights.plot(kind="barh", figsize=(7, 4))
plt.title("what affects tip size")
plt.xlabel("|coef|")
plt.tight_layout()
plt.savefig("tip_chart.png")
plt.show()
