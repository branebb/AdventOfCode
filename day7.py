import numpy as np
# A is at 10606,13707
# G is +0,-0 from H
# SHOVEL is between F and C => 2*SHOVEL - F - C = 0 => [2, -1, -1] * b = 0
# ['A', 'is', 'at', '10606,13707'] => A = (10606, 13707) => [1] * b = []
# ['B', 'is', '+17,-161', 'from', 'A'] B - A = d => [1 -1] * b = d
# ['C', 'is', '-91,+60', 'from', 'D'] 
# JNDH is +160,-250 from NR
# KMD is between KCSFNS and BCS

keys = []
commands = []

ip = input()
while len(ip) != 0:
    newip = ip.split()
    commands.append(newip)

    if newip[2] == 'at':
        names = [newip[0]]
    elif newip[3] == 'from':
        names = [newip[0], newip[4]]
    elif newip[2] == 'between':
        names = [newip[0], newip[3], newip[5]]

    for name in names:
        if name not in keys:
            keys.append(name)

    ip = input()

a = np.zeros((len(commands), len(keys)))
b = np.zeros((len(commands), 2))
print(a[0][0])
for i, cm in enumerate(commands):
    if cm[2] == 'at':
        nums = cm[-1].split(',')
        a[i][keys.index(cm[0])] = 1
        b[i][0] = int(nums[0])
        b[i][1] = int(nums[1])
    elif cm[3] == 'from':
        nums = cm[2].split(',')
        a[i][keys.index(cm[0])] = 1
        a[i][keys.index(cm[-1])] = -1
        b[i][0] = int(nums[0])
        b[i][1] = int(nums[1])
    elif cm[2] == 'between':
        # SHOVEL is between F and C => 2*SHOVEL - F - C = 0 => [2, -1, -1] * b = 0
        a[i][keys.index(cm[0])] = 2
        a[i][keys.index(cm[-3])] = -1
        a[i][keys.index(cm[-1])] = -1


x, _, _, _ = np.linalg.lstsq(a, b, rcond=None)
print("Solution x:", x[keys.index("X")])