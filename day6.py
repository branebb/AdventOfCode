

dict = {}

ip = input()
while(len(ip) != 0):
    a = ip.split("-")[0]
    b = ip.split("-")[1].split(",")
    for el in b:
        if el not in dict.keys():
            dict[el] = 1
        else:
            dict[el] += 1
        
        if a not in dict.keys():
            dict[a] = 1
        else:
            dict[a] += 1
    ip = input()


storage_sorted = sorted(dict.items(), key=lambda item: item[1], reverse=True)
print(storage_sorted)