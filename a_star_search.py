import heapq

def h(state,goal):
  distance = 0

  for i in range(9):
    if state[i] != 0:
      j = goal.index(state[i])
      distance += (abs(i//3 - j//3) + abs(i%3 - j%3))

  return distance

def astar(start,goal):
  pq = []
  heapq.heappush(pq,(h(start,goal),0,start))
  visited = set()
  parent = {start:None}

  while pq:
    f,g,state = heapq.heappop(pq)

    if state == goal:
      path = []
      while state is not None:
        path.append(state)
        state = parent[state]

      path.reverse()
      return path

    if state in visited:
      continue

    visited.add(state)

    zero = state.index(0)
    r,c = zero//3,zero%3

    moves = [(0,1),(1,0),(0,-1),(-1,0)]

    for dr,dc in moves:
      nr = dr+r
      nc = dc+c

      if (0 <= nr < 3) and (0 <= nc < 3):
        new_zero = nr*3 + nc

        new_state = list(state)
        new_state[zero],new_state[new_zero] = new_state[new_zero],new_state[zero]
        new_state = tuple(new_state)

        if new_state not in visited:
          new_g = g+1
          new_f = new_g+h(new_state,goal)
          parent[new_state] = state
          heapq.heappush(pq,(new_f,new_g,new_state))

  return None

try:
  start = list(map(int,input("enter the start state configuration.").split()))
  if len(start) != 9:
      raise ValueError("invalid input")

  start = tuple(start)
except Exception as e:
  print("invalid input")

goal = (1,2,3,4,5,6,7,8,0)

path = astar(start,goal)

if path:
  for state in path:
    print(state)
else:
  print("no solution found")
