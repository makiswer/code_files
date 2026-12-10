""""Автомат получает на вход четырёхзначное число. По этому числу строится новое число по следующим правилам:

    Складываются первая и последняя, а также первая и вторая цифры исходного числа.
    Полученные два числа записываются друг за другом в порядке неубывания (без разделителей).

Пример. Исходное число: 1234. Суммы: 1 + 4 = 5; 1 + 2 = 3. Результат: 35."""
'''caunt = 10000

while  caunt > 1000:
    caunt -= 1
    number = str(caunt)
    oun = number[0]
    fo = number[-1]
    twu = number[1]
    frie = number[2]
    oun_1 = str(int(oun) + int(fo))
    twu_2 = str(int(twu) + int(frie))
    sum_1 = str(min(oun_1, twu_2)) + str(max(oun_1, twu_2))
    if sum_1 == "15":
        break
print(caunt)'''

caunt = 10000
while caunt > 1000:
    caunt -= 1
    num = str(caunt)
    a = int(num[0]) + int(num[1])
    b = int(num[1]) + int(num[2])
    c = int(num[2]) + int(num[3])
    a_b_c_min = str(min(a, b, c))
    a_b_c = str(min(a, b, c) + max(a, b, c))
    if a_b_c == "169" :
        break
print(caunt)          
print(a) 
print(b)   
print(c)   
print(a_b_c_min)   
print(a_b_c)     

