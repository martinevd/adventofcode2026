adj = {}

with open("input.txt", encoding="utf-8") as f:
    for line in f:
        light, neighbours = line.strip().split("-")

        for neighbour in neighbours.split(","):
            adj.setdefault(int(light), set()).add(int(neighbour))
            adj.setdefault(int(neighbour), set()).add(int(light))

N = len(adj)
L = int(N**0.5) - 1

def star1():
    # On élimine à chaque fois les bords, jusqu'a arriver au carré de taille 1x1 qui est forcément le centre
    eliminated = set()
    last_border = set()

    # On cherche le premier bord
    for c in adj:
        if len(adj[c]) < 4:
            last_border.add(c)

    # On élimine don les L//2 bords
    for i in range(L // 2):
        next_border = set()

        for case_border in last_border:
            eliminated.add(case_border)

            for c in adj[case_border]:
                if c not in eliminated and c not in last_border:
                    next_border.add(c)

        last_border = next_border

    # Puis on regarde la seule case non éliminée
    for c in adj:
        if c not in eliminated:
            return c

print("Star 1: ", star1())

def distance(p, q):
    # Distance de mannathan
    if p == q:
        return 0

    last_circle = adj[p]
    vu = {p}

    for c in last_circle:
        vu.add(c)

    d = 1

    while True:
        if q in last_circle:
            return d

        new_circle = set()

        for c_circle in last_circle:
            for c in adj[c_circle]:
                if c not in vu:
                    vu.add(c)
                    new_circle.add(c)

        if not new_circle:
            return False

        last_circle = new_circle
        d += 1


def star2():
    # On note A le coin supérieur gauche et B le coin supérieur droit du carré.
    # L = sqrt(N) - 1 est la distance entre deux coins adjacents.
    # On note dA et dB leurs distances respectives à la case 1 de coordonnées (47,30).
    # On a le système :
    # (1) |xA-47| + |yA-30| = dA
    # (2) |xB-47| + |yB-30| = dB
    # Puisque la case 1 appartient au carré :
    # xA <= 47 <= xB et yA = yB <= 30 et xB = xA + L.
    # Le système devient :
    # (1) 47 - xA + 30 - yA = dA
    # (2) xA + L - 47 + 30 - yA = dB
    # En réarrangeant :
    # (1) xA + yA = 77 - dA
    # (2) xA + L - yA = dB + 17
    # En faisant (2) - (1) :
    # L - 2*yA = dB + dA - 60
    # Donc yA = 30 + (L - dB - dA)/2
    # En injectant dans (1), on obtient finalement :
    # xA = 47 + (dB - dA - L)/2 et yA = 30 + (L - dB - dA)/2

    # Maintenant, on cherche les coordonnées (x,y) de la case 2026.
    # On note d1 et d2 ses distances respectives aux coins A et B.
    # On a le système :
    # (3) |x-xA| + |y-yA| = d1
    # (4) |x-xB| + |y-yA| = d2
    # Puisque xA <= x <= xB et y >= yA :
    # (3) x - xA + y - yA = d1
    # (4) xB - x + y - yA = d2
    # En réarrangeant et en utilisant xB = xA + L :
    # (3)  x + y = d1 + xA + yA
    # (4) -x + y = d2 - xA - L + yA
    # En faisant (3) - (4) :
    # 2*x = d1 - d2 + 2*xA + L
    # En faisant (3) + (4) :
    # 2*y = d1 + d2 + 2*yA - L
    # On obtient finalement les coordonnées de la case 2026 :
    # x = xA + (d1 - d2 + L)/2 et y = yA + (d1 + d2 - L)/2

    # Reste à déterminer les ID des coins A et B.
    # Pour chaque point p de coordonnées (x,y) du carré :
    # x - xA + y - yA = d(A,p)
    # ie xA + yA = x + y - d(A,p)
    # Donc, puisque xA + yA est constant, A doit vérifier :
    # x1 + y1 - d(A,p1) = x2 + y2 - d(A,p2) = x3 + y3 - d(A,p3)
    # De même, pour le coin supérieur droit B :
    # xB - x + y - yB = d(B,p)
    # ie xB - yB = x - y + d(B,p)
    # Donc, puisque xB - yB est constant, B doit vérifier :
    # x1 - y1 + d(B,p1) = x2 - y2 + d(B,p2) = x3 - y3 + d(B,p3)

    A, B = None, None

    # Identification des coins A et B
    for c in adj:
        if len(adj[c]) == 2:
            d1 = distance(1, c)
            d2 = distance(2, c)
            d3 = distance(3, c)

            if 77 - d1 == 88 - d2 == 91 - d3:
                A = c
                dA = d1

            if 17 + d1 == -30 + d2 == 21 + d3:
                B = c
                dB = d1
    
        if A is not None and B is not None:
            break

    # Calcul des coordonnées du coin supérieur gauche
    xA = 47 + (dB - dA - L) // 2
    yA = 30 + (L - dB - dA) // 2

    # Calcul des distances aux coins A et B
    d1 = distance(A, 2026)
    d2 = distance(B, 2026)

    # Calcul des coordonnées de la case 2026
    x = xA + (d1 - d2 + L) // 2
    y = yA + (d1 + d2 - L) // 2

    return x, y


print("Star 2: ", star2())