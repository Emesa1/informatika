f = open('1.txt')
res = []
n = 0
for i in range(100, 1001):
    if i % 6 ==0 and i %4 != 0:
        f.write(i)
        n += 1
        res.append(i)
f.close()
# print(res)
print(n)