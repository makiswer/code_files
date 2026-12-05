num = 534
for i in range(100, 1000):  # 1000, чтобы проверить и число 999
    sum_1 = str(int(str(i)) + int(str(num))) + str(int(str(i)) + int(str(num))) + str(int(str(i)) + int(str(num)))
    if sum(map(int, sum_1)) == 13:
        break
print(i)
