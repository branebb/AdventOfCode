field = []

ip = input()
n = len(ip)
field.append(ip)

for i in range(n - 1):
    inp = input()
    field.append(inp)

def findsquare(i_start, j_start):
    dist = 0
    print("Startam od: ", field[i_start][j_start+1:])
    for el in field[i_start][j_start+1:]:
        # if i_start + dist < n and el == '#' and field[i_start+dist][j_start] == '#' \
        # and field[i_start+dist][j_start+dist] == '#':
        if el == '#' and i_start + dist < n and field[i_start+dist][j_start] == '#' and \
        field[i_start+dist][j_start + dist] == '#':
            dist += 1
            print("Pronaso #, na lokaciji: ", dist)
            print("Na lokaciji ", i_start + dist, " el ", field[i_start+dist][j_start])
            print("Na lokaciji ", j_start + dist, " el ", field[i_start+dist][j_start + dist])
            # print()
            
            return 1
        else:
            dist += 1 

    return 0
#...#
#...#
#...#
#...#
#...#


cnt = 0
for i, row in enumerate(field):
    for j, el in enumerate(row):
        if field[i][j] == '#':
            cnt += findsquare(i, j)

print(cnt)
# for i, row in enumerate(field):
#     tree_rows = []
#     for j, el in enumerate(row):
#         if el == '#':
#             tree_rows.append(j)
#     # print(tree_rows)
#     for k, left in enumerate(tree_rows):
#         for w, right in enumerate(tree_rows[k+1:]):
#             dist = right - left
#             if i + dist < n and field[i+dist][left] == '#' and field[i+dist][right] == '#':
#                 cnt += 1

# print(field[2][0:]) 
