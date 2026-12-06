N = 0
R = 0
while R <= 97:
    N += 1
    n_1 = bin(N) [2:]
    if N % 2 == 0:
        R = int(n_1 + "01", 2)
    if N % 2 != 0:
        R = int(n_1 + "10", 2 )
print(N)

    



