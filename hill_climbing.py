def hill(start):
  curr = start

  while True:
    neighbours = [curr-1,curr+1]
    best = max(neighbours,key=lambda x: -(x*x)+10*x)

    if((-(best*best) + 10*best) <= (-(curr*curr)+10*curr)):
      break

    curr = best
  return curr


try:
  start = int(input("enter the starting value"))

except Exception as e:
  print("error:",e)

res = hill(start)

print("maximum value at x is = ",hill(start))
print("maximum function value at x =",(-(res*res)+10*res))
