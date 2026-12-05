f  = open("9.csv")
# line = f.readline()
# parts = line.split(";")
# print(parts)
n = 0
maxS = 0
for line  in f:
    parts = line.split(";")
    parts[0] = int(parts[0])
    parts[1] = int(parts[1])
    parts[2] = int(parts[2])
    summa = sum(parts)
    if summa > maxS:
        maxS=summa
        n += 1
print(maxS, n)