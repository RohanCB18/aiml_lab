from collections import Counter
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import numpy as np

data = load_iris()
X = data.data
y = data.target

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size = 0.2,random_state = 42)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

def knn_predict(x,k=5):
  distances = []
  for i in range(len(X_train)):
    d = np.sqrt(np.sum((X_train[i]-x)) ** 2)
    distances.append((d,y_train[i]))

  distances.sort()
  labels = [label for _,label in distances[:k]]
  return Counter(labels).most_common(1)[0][0]

predictions = []
for x in X_test:
  predictions.append(knn_predict(x))

accuracy = np.mean(np.array(predictions)==y_test)

print("the accuracy is: ",accuracy*100)

try:
  sepal_length = float(input(" enter sepal length "))
  sepal_width = float(input(" enter sepal width "))
  petal_length = float(input(" enter petal length "))
  petal_width = float(input(" enter petal width "))

  user_input = np.array([
      [sepal_length,sepal_width,petal_length,petal_width]
  ])

  user_input = scaler.transform(user_input)

  pred = knn_predict(user_input[0])

  names = ["setosa","versicolor","virginica"]

  print("the class is",names[pred])

except Exception as e:
  print("error",e)
