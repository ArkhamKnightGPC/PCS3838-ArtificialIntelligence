import numpy as np

from datasets import *
from functions import *

def initialize_regression_parameters(X):
    _, column_count = X.shape
    weights = np.zeros(column_count)
    bias = 0
    return weights, bias

def regression(X, weights, bias):
    regression = np.dot(X, weights) + bias
    return regression

def gradient_descent(
    X,
    y,
    weights,
    bias,
    learning_rate,
    epochs,
):
    m = y.shape[0]
    for _ in range(epochs):
        # y_pred = y - np.dot(X, weights) - bias
        # com isso temos del y_pred/ del bias = 1
        #              e del y_pred/ del weights = X.T
        y_pred = regression(X, weights, bias)
        err = y_pred - y

        # perda MSE
        loss = (1 / (2 * m)) * np.sum(err**2)

        #queremos minimizar a perda MSE => loss_MSE(bias_{t}, weights_{t}) = 1/2 * (y - y_pred_{t})**2
        #                                                                  = 1/2 * np.dot( (y - y_pred_{t}).T, (y - y_pred_{t}))

        #calculamos derivada com relação a y_pred, que vamos usar na regra da cadeia
        # regra para derivar esse produto interno está no matrix cookbook (pág.11) https://www.math.uwaterloo.ca/~hwolkowi/matrixcookbook.pdf
        # del loss_MSE(bias_{t}, weights_{t}) / del y_pred_{t} = - (y - y_pred_{t}) = err

        #slide 43: theta_{t+1} = theta_{t} - learning_rate * grad_{theta} J(theta{t})
        #                      = (bias_{t}, weights_{t}) - learning_rate * grad_{bias, weights} loss_MSE(bias_{t}, weights_{t})

        # CALCULO DO GRADIENTE:
        # grad_{bias, weights} loss_MSE(bias_{t}, weights_{t}) = [ del loss_MSE(bias_{t}, weights_{t})/ del bias_{t},
        #                                                          del loss_MSE(bias_{t}, weights_{t})/ del weights_{t} ]
        #                                                      = [ (del loss_MSE(bias_{t}, weights_{t})/ del y_pred_{t}) * (del y_pred_{t}/ del bias_{t}),
        #                                                          (del loss_MSE(bias_{t}, weights_{t})/ del y_pred_{t}) * (del y_pred_{t}/ del weights_{t})]
        #                                                      = [ 1/m * np.sum(err),
        #                                                         1/m * np.dot(X.T, err)]
        bias = bias - learning_rate * (1 / m) * np.sum(err)
        weights = weights - learning_rate *(1 / m) * np.dot(X.T, err)
    return weights, bias

# NÃO EDITE ABAIXO--------------------------------------

seed = int(input())
learning_rate = float(input())
epochs = int(input())
train_size = float(input())
max_mse = float(input())

df = load_yacht()
X, y = yacht_xy(df)
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    train_size=train_size,
    seed=seed
)


initial_weights, bias = initialize_regression_parameters(
    X_train
)



weights, bias = gradient_descent(
    X_train,
    y_train,
    initial_weights,
    bias,
    learning_rate=learning_rate,
    epochs=epochs
)


y_train_hat = regression(
    X_train,
    weights,
    bias
)

y_test_hat = regression(
    X_test,
    weights,
    bias
)


train_loss = mse_half(
    y_train,
    y_train_hat
)

test_loss = mse_half(
    y_test,
    y_test_hat
)


if test_loss < max_mse:
    print("OK")
else:
    print(f"Valor invalido {test_loss}")