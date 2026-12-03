import math

def alphabeta(node,depth,alpha,beta,maximizing):
  if depth == 0 or not isinstance(node,list):
    return node

  if maximizing:
    best = -float('inf')

    for child in node:
      value = alphabeta(child,depth-1,alpha,beta,False)
      best = max(value,best)
      alpha = max(alpha,best)

      if beta <= alpha:
        break

    return best

  else:
    best = float('inf')

    for child in node:
      value = alphabeta(child,depth-1,alpha,beta,True)
      best = min(value,best)
      beta = min(beta,best)

      if beta <= alpha:
        break

  return best


try:
  tree = list(map(int,input("enter leaf nodes of the tree").split()))

  if len(tree) == 0:
    raise ValueError("invalid input")

except Exception as e:
  print("error",e)

depth = int(math.floor(math.log2(len(tree))))

print("the optimal value is ",alphabeta(tree,depth,-math.inf,math.inf,True))
