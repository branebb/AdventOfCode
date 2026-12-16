dict = {}

ip = input()
while(len(ip) != 0):
    a = ip.split("-")[0]
    b = ip.split("-")[1].split(",")
    for el in b:
        if el not in dict.keys():
            dict[el] = [a]
        else:
            dict[el].append(a)
        
        if a not in dict.keys():
            dict[a] = [el]
        else:
            dict[a].append(el)
    ip = input()

# 7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3

#function to rebuild a solutio was made with Claude code, main idea was not.
def rebuild(adj):
    n = int(len(adj) ** 0.5)
    used = []

    # find a corner
    for k in adj:
        if len(adj[k]) == 2:
            start = k
            break

    # top row
    row = [start]
    used.append(start)
    while len(row) < n:
        last = row[-1]
        for x in adj[last]:
            if x not in used and len(adj[x]) < 4:   # stay on the edge
                row.append(x)
                used.append(x)
                break

    grid = [row]

    # other rows
    while len(grid) < n:
        new_row = []
        for above in grid[-1]:
            for x in adj[above]:
                if x not in used:
                    new_row.append(x)
                    used.append(x)
                    break
        grid.append(new_row)

    return grid

g = rebuild(dict)
# print(sol)
# print(sol[int(len(dict) ** 0.5 / 2)][int(len(dict) ** 0.5 / 2)])



# These functions also were Claude code, but the idea to generate all combinations of the grid not.
def rotate(grid):               # 90 degrees clockwise
    n = len(grid)
    new = []
    for r in range(n):
        row = []
        for c in range(n):
            row.append(grid[n - 1 - c][r])
        new.append(row)
    return new


def mirror(grid):               # left <-> right
    new = []
    for row in grid:
        new.append(row[::-1])
    return new

def all_versions(grid):
    result = []
    g = grid
    for i in range(4):
        result.append(g)
        g = rotate(g)
    g = mirror(g)
    for i in range(4):
        result.append(g)
        g = rotate(g)
    return result

all_grids = all_versions(g)

final_grid = []
for grid in all_grids:
    n = len(grid)
    for i, row in enumerate(grid):
        for j, el in enumerate(row):
            if el == '1':
                if i-18 >= 0 and j+29 < n and i+9 < n and \
                    grid[i-18][j+29] == '2' and grid[i+9][j+5] == '3':
                    final_grid = grid
                    one_i, one_j = i, j

for i, row in enumerate(final_grid):
    for j, el in enumerate(row):
        if el == '2026':
            print(f"{i - one_i + 47},{j - one_j + 30}")