field = []

ip = input()
n = len(ip)
field.append(ip)

for i in range(n - 1):
    inp = input()
    field.append(inp)


cnt = 0
for i, row in enumerate(field):
    tree_rows = []
    for j, el in enumerate(row):
        if el == '#':
            tree_rows.append(j)
    # print(tree_rows)
    for k, left in enumerate(tree_rows):
        for w, right in enumerate(tree_rows[k+1:]):
            dist = right - left
            if i + dist < n and field[i+dist][left] == '#' and field[i+dist][right] == '#':
                cnt += 1

print(cnt) 

#    #.###
#    .##.#
#    ##.##
#    .#.#.
#    .##.#
