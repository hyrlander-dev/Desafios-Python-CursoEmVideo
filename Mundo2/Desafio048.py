total = 0
for cont in range(0,501,1):
    n1 = cont % 2
    n2 = cont % 3
    if n1 == 1 and n2 == 0:
        total += cont
print(total)
    