f = open("2.txt")
n = 0
min = 10000
for line in f:
    i = int(line)
    if i % 4 == 0:
        a = str(i)[-1]
        if int(a) == 2:
            n += 1
            if


