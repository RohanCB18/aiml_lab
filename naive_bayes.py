import math
from collections import Counter

X = ["good movie","great movie","bad movie","poor movie"]
y = ["positive","positive","negative","negative"]

classes = set(y)
cp = Counter(y)
fp = {c : Counter() for c in classes}

for text,cls in zip(X,y):
  fp[cls].update(text.split())

vocab = set()
for text in X:
  vocab.update(text.split())

n = len(X)

def predict(text):
  scores = {}

  for c in classes:
    words = text.split()
    total = sum(fp[c].values())
    score = math.log(cp[c]/n)

    for w in words:
      score += math.log((1+fp[c][w])/(total+len(vocab)))

    scores[c] = score
  return max(scores,key=scores.get)


try:
  t = input("enter input")

  if len(t) == 0:
    raise ValueError("invalid input, try again")

  print("class: ",predict(t))

except Exception as e:
  print("error",e)
