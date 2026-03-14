import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.metrics import mean_squared_error

url = "https://archive.ics.uci.edu/static/public/186/data.csv"
data = pd.read_csv(url)

print("Primeras filas del dataset:")
print(data.head())

data_subset = data[data['quality'].isin([5,6])]

print("Registros por calidad:")
print(data_subset['quality'].value_counts())

X = data_subset.iloc[:, 0:10]
y = data_subset['alcohol']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=10
)

mlp = MLPRegressor(
    hidden_layer_sizes=(100),
    random_state=10,
    activation='tanh',
    max_iter=1000
)
mlp.fit(X_train, y_train)

y_pred = mlp.predict(X_test)

mse = mean_squared_error(y_test, y_pred)

print("Mean Squared Error:", mse)