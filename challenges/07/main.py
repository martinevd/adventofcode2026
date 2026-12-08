"""
Ca revient à résoudre un système à n (nombre d'instructions) équations pour m (les chaines de lettres) inconnus.

X is at x,y revient à l'équation linéaire (et triviale) X = (x,y)
X is between Y and Z revient à l'équation linéaire: X = (Y+Z)/2 ie 2*X - Y - Z = 0
X is dx,dy from Y revient à léquation linéaire: X = Y+(dx,dy) ie X - Y = (dx,dy)

Pour prendre un exemple, sinon a exactement les instruction si dessus on aurait le système AX = B où:

A =
   ( 1  0  0 )
   ( 2 -1 -1 )
   ( 1 -1  0 )

X = 
    ( X )
    ( Y )
    ( Z )
B = 
    ( x  y  )
    ( 0  0  )
    ( dx dy )

Et pour résoudre ce système, on peut utiliser le Pivot de Gauss !

Et puis retrouver les coordonnées de notre chaine de lettre L
Il suffit, après avoir fait le pivot de Gauss, de regarder la ligne dans A où toutes les valeurs sont nulles sauf pour la colonne représentant L qui doit être à 1, puis de prendre les valeurs de B correspondantes.
"""


instructions = set()
all_letters = set()
with open("input.txt", encoding="utf-8") as f:

    for instruction in f:
        instruction = instruction.strip()
        (letter,tail) = instruction.split(" is ")
        all_letters.add(letter)
        if tail[:2] == "at":
            x,y = tail[3:].split(",")
            instructions.add(("at",(letter,int(x),int(y))))
        elif tail[:7] == "between":
            letter1,letter2 = tail[8:].split(" and ")
            all_letters.add(letter1)
            all_letters.add(letter2)
            instructions.add(("between", (letter, letter1, letter2)))
        else:
            dx,tail_ = tail.split(",")
            dy,letter_ = tail_.split(" from ")
            all_letters.add(letter_)
            instructions.add(("translation", (letter,letter_, int(dx), int(dy))))

n = len(instructions)
m = len(all_letters)
A = [[0]*m for _ in range(n)]
B = [[0,0] for _ in range(n)]

mapping = {letter: i for i, letter in enumerate(all_letters)}

for i, instruction in enumerate(instructions):
    kind, args = instruction
    if kind == "at":
        letter,x,y = args
        A[i][mapping[letter]] = 1
        B[i][0],B[i][1] = x,y
    if kind == "between":
        letter,letter1,letter2 = args
        A[i][mapping[letter]] += 2
        A[i][mapping[letter1]] -= 1
        A[i][mapping[letter2]] -= 1
    if kind == "translation":
        letter,letter_,dx,dy = args
        A[i][mapping[letter]] += 1
        A[i][mapping[letter_]] -= 1
        B[i][0],B[i][1] = dx,dy

def pivot_gauss():
    i,j = 0,0
    while i < n and j < m :
        #Pivot search
        swapped = False
        for k in range(i,n):
            if A[k][j] != 0:
                A[i],A[k] = A[k],A[i]
                B[i],B[k] = B[k], B[i]
                swapped = True
                break
        if not swapped:
            j += 1
            continue

        #Pivot normalization
        p = A[i][j]
        A[i] = [A[i][k]/p for k in range(m)]
        B[i] = [B[i][k]/p for k in range(2)]

        #Coeff elimination
        for k in range(n):
            c = A[k][j]
            if k != i and c != 0:
                A[k] = [A[k][l] - c*A[i][l] for l in range(m)]
                B[k] = [B[k][l] - c*B[i][l] for l in range(2)]

        i+=1
        j+=1
        
pivot_gauss()

def search_position(letter):
    j = mapping[letter]
    for i in range(n):
        if A[i][j] == 1:
            go_next = False
            for k in range(m):
                if j != k and A[i][k] != 0:
                    go_next = True
                    break
            
            if go_next:
                continue
            return int(B[i][0]),int(B[i][1])
    return None

def star1():
   return search_position("SHOVEL")

def star2():
   return search_position("X")

print("Star 1:",star1())
print("Star 2:",star2())