with open("input.txt", encoding="utf-8") as f:
    barecodes = [barecode.strip() for barecode in f]


def find_len_pattern(barecode):
    """ 
    Soit k la longueur d'un motif
    Grossomodo, on coupe le barecode en part de k
    Pour que k soit correcte, il faut que chaque couleur soit identique aux couleurs à la même place sur toutes les autres parts. (NOTE : on suppose que si on voit "?", il prend la couleur que l'on souhaite avoir)
    Donc si on pose 0 <= i < k, il faut que chaque couleur appartenant à la classe d'équivalence de i modulo k soit les mêmes.

    Comme on cherche k le plus petit, on vérifie la condition en commencant par k=1 puis en l'incrémentant petit à petit jusqu'à que la condition fonctionne (nécessairement si on arrive à k = n, il y a une couleur par classe d'équivalence et la condition est forcément respectée).
    """
    n = len(barecode)
    for k in range(1,n+1):
        equi = [""]*k
        valid = True
        for i in range(n):
            c = barecode[i]
            if  c == "?":
                continue
            r = i % k
            if equi[r] == "":
                equi[r] = c
            elif equi[r] != c:
                valid = False
                break
        if valid:
            return k


def star1():
    count = 0
    for barecode in barecodes:
        count += find_len_pattern(barecode)

    return count

def star2():
    barecode = ""
    for portion in barecodes:
        barecode += portion
    return find_len_pattern(barecode)

print("Star 1: ", star1())
print("Star 2: ", star2())
