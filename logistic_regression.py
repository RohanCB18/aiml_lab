import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = load_breast_cancer()
X = data.data
y = data.target

X_train,X_test,y_train,y_test = train_test_split(
    X,y,test_size=0.2,random_state=42
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

def sigmoid(z):
  return 1 / (1+ np.exp(-z))

w = np.zeros(X_train.shape[1])
b = 0
lr = 0.01
epochs = 1000

for i in range(epochs):
  z = np.dot(X_train,w)+b
  y_pred = sigmoid(z)

  dw = np.dot(X_train.T,(y_pred-y_train))/len(y_train)
  db = np.sum((y_pred-y_train)/len(y_train))

  w = w - lr*dw
  b = b - lr*db


y_pred = sigmoid(np.dot(X_test,w)+b)
y_pred = (y_pred>=0.5).astype(int)

accuracy = np.mean(y_pred==y_test)
print("accuracy ",accuracy*100)
try:
  plt.scatter(range(len(y_test)),y_test,label="actual")
  plt.scatter(range(len(y_pred)),y_pred,label="prediction")

  plt.xlabel("test samples")
  plt.ylabel("classes")
  plt.title("actual vs prediction")
  plt.legend()
  plt.show()

except Exception as e:
  print("error",e)
