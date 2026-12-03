trees = set()

n,m = 0,0
with open("input.txt", encoding="utf-8") as f:
    n = 0
    for line in f:
        m = 0
        for loc in line.strip():
            if loc == "#" :
                trees.add((n,m))
            m +=1
        n +=1 

def star1():
    count = 0
    for (i,j) in trees:
        for k in range(1,min(n-i,m-j)):
            count += (i,j+k) in trees and (i+k,j) in trees and (i+k,j+k) in trees
    return count

print("Star 1:", star1())

def star2():
    # Je calcule une diagonale à partir de deux points, je calcule la deuxième diagonale et vérifie qu'elle existe à partir des autres points
    count = 0
    for a in trees:
        for c in trees:
            if a < c:
                x_a, y_a = a
                x_c, y_c = c

                dx = x_c - x_a
                dy = y_c - y_a

                mx = (x_a + x_c) / 2
                my = (y_a + y_c) / 2

                b = (mx - dy/2, my + dx/2)
                d = (mx + dy/2, my - dx/2)

                count += b in trees and d in trees
    return count // 2 # Divisé par 2 car quand je compte deux fois une paire de diagonale
            
print("Star 2:", star2())