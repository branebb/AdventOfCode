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

nums = []
for third in commands:
    for second in commands:
        for first in commands:
            one = translate(first, '0')
            nums.append(int(one))
            two = translate(second, one)
            nums.append(int(two))
            three = translate(third, two)
            nums.append(int(three))

print(sum(list(set(nums))))