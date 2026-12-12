#в строке семь чисел, что-то надо сделать
f = open('9var01.csv')
n = 1
res = []
for line in f:
    parts = list(map(int, line.split(';')))
    for  i in parts:
        if  parts.count(i) == 3:
            if parts not in res:
                res.append(parts)

for i in res:
    print(i)

