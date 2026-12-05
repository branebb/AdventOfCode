# r o y g b v  r o y g b v roygbv roygbv
# 0 1 2 3 4 5  0 1 2 3 4 5 
# 3 -> 1 = 4, 5 - 3 + 1 + 1
# obbvb
# ro
# cnt = 0
# left = 0
# dists = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

# ip = input()
# for el in ip:
#     right = dists[el]
#     if left == right:
#         cnt += 6
#     if left > right:
#         cnt += (6 - left + right)
#     else:
#         cnt += (right - left)
#     left = right
#     # print(cnt)


# r o y g b v  r o y g b v roygbv roygbv


ip = input()
freqs = {'r': 0, 'v': 0, 'b': 0, 'g': 0, 'y': 0, 'o': 0}
for el in ip:
    freqs[el] += 1



# vrvbvg
# r vvv b g
# 6 566 5 5 

# rybryb
# rr bb yy
# 66 46 46



cnt2 = 0
dist = 5
for key, value in freqs.items():
    if key == 'r':
        cnt2 += 6*value
        continue
    
    if value == 0:
        dist -= 1
    else:
        cnt2 += dist+(value-1)*6
        dist = 5

print(cnt2)
