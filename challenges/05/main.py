with open("input.txt", encoding="utf-8") as f:
    legit_ops = f.read().split(" ")
N = len(legit_ops)
map_legit_op = {i:legit_ops[i] for i in range(N)}

all_ops = {}
for k in range(10):
    k_str = str(k)

    #Append
    all_ops["["+k_str+"]"] = lambda x,k=k:append(x,k)

    #Multiply
    all_ops["[*"+k_str+"]"] = lambda x,k=k:multiply(x,k)

    #Divide
    all_ops["[/"+k_str+"]"] = lambda x,k=k:divide(x,k)

    for l in range(10):
        if k!=l:
            #Replace
            all_ops["["+k_str+"->"+str(l)+"]"] = lambda x,k=k,l=l:replace(x,k,l)
#Octal
all_ops["[oct]"] = lambda x:octal(x)

#Bksp
all_ops["[bksp]"] = lambda x:bksp(x)


def append(x,A):
    return x*10+A

def multiply(x,A):
    return x*A

def divide(x,A):
    return x//A

def replace(x, A, B):
    u = x % 10 #Chiffre des unites
    u = B if u == A else u

    if x < 10:
        return u

    return u + 10 * replace(x//10, A, B)

def octal(x):
    d = x//8
    r = x%8
    if d == 0:
        return r
    return r + 10 * octal(d)

def bksp(x):
    return x//10

def apply_op(ops,x=0):
    for op in ops:
        x = all_ops[op](x)
    return x

def numb_to_ops(n):
    d = (n-1) // N
    r = (n-1) % N
    if n == 0:
        return []
    return numb_to_ops(d) + [map_legit_op[r]]

def star1():
    numbers = set()
    total = 0 
    for k in range(1,4):
        total += N**k
    for i in range(1,total +1):
        numbers.add(apply_op(numb_to_ops(i)))

    count = 0
    for n in numbers:
        count += n
    
    return count


def star2():
    #On sait qu'on part de 0. Il suffit alors de voir tous les nombres qu'on peut faire à partir de 0 en une opération puis recommencer avec ces nombres
    #Si on retombe sur un nombre déjà traité alors ça sert à rien de répéter toutes les opérations qu'on a fait puisqu'on l'a déjà traité.
    #Comme le microonde ne peut dépaser 9999, et qu'à chaque traitement on retire un nombre à regarder alors d'après la descente infinie de Fermat, le programme termine :D
    to_see = [0]
    vu = [False]*10000
    while len(to_see) != 0:
        x = to_see.pop()
        vu[x] = True
        for op in legit_ops:
            y = apply_op([op],x)
            if y < 10000 and not vu[y]:
                to_see.append(y)

    count = 0
    for i in range(10000):
        count += i*vu[i]
    return count


print("Star 1: ", star1())
print("Star 2: ", star2())