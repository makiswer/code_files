from itertools import product
const = 0
f = sorted(["Т", "Е", "О", "Р", "И", "Я"])  # Сортируем по алфавиту
for p in product(f, repeat=6):  # repeat — длина слова
    slovo = "".join(p)
    const += 1
    if slovo[0] != 'Е' and slovo[0] != 'И' and slovo[0] != 'И':
        if slovo.count("Я") == 1 :
            if const % 2 == 0:
                break
print(const, slovo)
