import numpy as np
import random 
import time
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

a = np.zeros((20,20))

row, col = a.shape
print(row, col)


for i in range (row):
    for j in range (col):
        rng = random.randint(1,100)
        if rng < 20:
            a[i,j] = 1


a[0,0] = 2
b=a.copy()

def moving_better(i, j, move, num_food):
    moves = [[-1,0], [1,0], [0,-1], [0,1]] #up, down, left, right
    x, y = moves[move]

    new_i = i+x
    new_j = j+y

    if 0<=new_i<row and 0<=new_j<col:
        # Check if the tab being moved to has food, and if so, append
        if a[new_i,new_j] == 1:
            num_food = num_food+1
        a[i,j] = 0
        a[new_i,new_j] = 2 
        return new_i, new_j, num_food

    return i, j, num_food

# def moving(move):
#     if move == 0 and i > 0: #Left
#         a[i,j] = 0
#         # Check if the tab being moved to has food, and if so, append
#         a[i-1,j] = 2
#     elif move == 1 and i < row-1: #Right
#         a[i,j] = 0
#         a[i+1,j] = 2
#     elif move == 2 and j > 0: #Up
#         a[i,j] = 0
#         a[i,j-1] = 2
#     elif move == 3 and j < col-1: #Down
#         a[i,j] = 0
#         a[i,j+1] = 2

# for p in range(10):
#     for i in range (row):
#         for j in range (col):
#             if a[i,j] == 2:
#                 move = random.randint(0,3)
#                 num_food = moving_better(i, j, move, num_food)
#                 time.sleep(0.5)
#                 print(a)
num_food = 0
food = [0]
history = [(0,0)]
turns = [0]

i, j = [0,0]
for p in range(1000):
    move = random.randint(0,3)
    i, j, num_food = moving_better(i, j, move, num_food)
    food.append(num_food)
    history.append((i,j))
    turns.append(p+1)

print(num_food)
rows, col = zip(*history) # zips the elements of history into two separate lists

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12,4))
ax1.imshow(b)

#the two empty brackets initialise NO coordinates. we are making the agent without placing it yet. "ro" stands for red circle.
#the comma after "agent" unpacks the first variable of a list instead of assigning the variable to the list.
agent, = ax1.plot([],[], "ro")  

def update(frame):
    i, j = history[frame]
    agent.set_data([j],[i])
    return agent,

anim = FuncAnimation(fig, update, frames=len(history), interval=0.1, blit=True)


ax2.plot(turns, food)
ax2.set_xlabel("Turns")
ax2.set_ylabel("Food")
ax2.set_title("Turns vs Food gotten")
ax2.grid()

ax3.plot(col, rows, marker="o") #col is x coordinates and row is y coordinates
ax3.invert_yaxis() #because array has 0 as topmost row/coloumn but matplotlib would show 19 as topmost
ax3.grid()

plt.tight_layout()
plt.show()
