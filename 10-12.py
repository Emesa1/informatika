# f  = open("9.csv")
# # line = f.readline()
# # parts = line.split(";")
# # print(parts)
# n = 0
# numMaxSum = 0
# maxS = 0
# summlist = []
# for line  in f:
#     parts = line.split(";")
#     parts[0] = int(parts[0])
#     parts[1] = int(parts[1])
#     parts[2] = int(parts[2])
#     summlist.append(sum(parts))
#
# maxS = max(summlist)
# if summlist.count((maxS)) > 1:
#     for i in range(len(summlist)):
#         if summlist[i] == maxS:
#             print(i)
# else:
#     print("Меньше одного ")


f = open("9.csv")
c = 0 #количество треугольников
d = 0 #количество прямоугольных треугольников
for line in f:
    parts = line.split(";")
    parts[0] = int(parts[0])
    parts[1] = int(parts[1])
    parts[2] = int(parts[2])
    parts = sorted(parts)
    if parts[2] < parts[0] + parts[1]:
        c += 1
        if parts[2]**2 == parts[0]**2 + parts[1]**2:
            d += 1

print(c)
print(d)