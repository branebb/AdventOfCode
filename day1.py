
storage = {}

while(True):
    ip = input()
    if ip != "":
        if ip in storage.keys():
            storage[ip] += 1
        else:
            storage[ip] = 1
    else:
        break

storage_sorted = sorted(storage.items(), key=lambda item: item[1], reverse=True)

# print(int(storage_sorted[0][0]) * int(storage_sorted[1][0]) * int(storage_sorted[2][0]))
print(int(storage_sorted[-1][0]) * int(storage_sorted[-2][0]) * int(storage_sorted[-3][0]))