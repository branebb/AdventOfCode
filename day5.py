def translate(c, sum):
    if c in ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']:
        if sum == '0':
            sum = c
        else:
            sum += c
    
    elif c[0] == '*':
        sum = str(int(sum) * int(c[1]))

    elif c[0] == '/':
        if sum != '0':
            sum = str(int(sum) // int(c[1]))

    elif c[1] == '-':
        sum = sum.replace(c[0], c[-1])

    elif c == "oct":
        sum = str(oct(int(sum))[2:])

    elif c == "bksp":
        if sum != '0':
            sum = str(int(sum) // 10)

    return sum

ip = input()

commands = ip.replace("[", "").replace("]", "").split()
print(commands)

# [9] [*9] [/2] [1->9] [oct] [bksp]
# ['9', '*9', '/2', '1->9', 'oct', 'bksp']

# '0' -> [9] [*9] [/2] [1->9] [oct] [bksp] -> '9' '0' '0' '0' '0' '0' -> '9' '0' 
# '9' -> [9] [*9] [/2] [1->9] [oct] [bksp] -> '99' '81' '4' '9' '11' '0' ->

# part 1
# sols = ['0']

# def mapping(sols):
#     newsols = []
#     for s in sols:
#         for c in commands:
#             newsols.append(translate(c, s))

#     return newsols

# onenew = list(set(mapping(sols)))
# twonew = list(set(mapping(onenew)))
# threenew = list(set(mapping(twonew)))

# print(sum(list(map(int, threenew))))

# part 2
sols = []

def mapping(sols):
    newsols = []
    for s in sols:
        for c in commands:
            newsols.append(translate(c, s))
    return list(set(newsols))

tempsols = ['0']
while(True):
    newsols = mapping(tempsols)
    tempsols = []
    for el in newsols:
        if el not in sols and len(el) <= 4:
            sols.append(el)
            tempsols.append(el)
    if len(tempsols) == 0:
        break

print(sum(list(map(int, sols))))

    
    