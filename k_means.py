import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

data = load_iris()
X = data.data

def kmeans(X, k):
    centroids = X[:k].copy()

    for _ in range(100):
        labels = []

        for x in X:
            distances = [np.linalg.norm(x - c) for c in centroids]
            labels.append(np.argmin(distances))

        labels = np.array(labels)

        new_centroids = []

        for i in range(k):
            points = X[labels == i]
            new_centroids.append(np.mean(points, axis=0))

        new_centroids = np.array(new_centroids)

        if np.allclose(centroids, new_centroids):
            break

        centroids = new_centroids

    return centroids, labels


k = 3
centroids, labels = kmeans(X, k)

plt.scatter(X[:, 0], X[:, 1], c=labels)
plt.scatter(centroids[:, 0], centroids[:, 1], marker='x')

plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.title("K-Means Clustering")
plt.legend()
plt.show()
