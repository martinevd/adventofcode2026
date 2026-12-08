from math import ceil #Pour une fois j'importe car la partie entière n'est pas le plus intéressant à implémenter

with open("input.txt", encoding="utf-8") as f:
    line1, line2, line3 = f.read().splitlines()
    seed = line1[6:]
    pw_start = int(line2[16:])
    pw_length = int(line3[17:])

s = len(seed)

def reverse(c):
    result = ""
    for i in range(len(c)-1,-1,-1):
        result += c[i]
    return result

def find_password_naive(p,lp):
    last_chain = seed
    N = 0
    while True:
        if len(last_chain) >= p + lp:
            return last_chain[p:p + lp]
        last_chain += reverse(last_chain[N:2*N+1])
        N += 1

def search_step(b):
    #n tq L_n >= b <=> s + n(n+1)/2 >= b <=> n**2+n-2(b-s) >=0
    #Comme n>=0 => n = partie_entiere_sup((sqrt(1+8(b-s)) - 1) / 2)
    if b <= s:
        return 0
    return ceil(((1 + 8*(b-s))**0.5 - 1) / 2)

def search_chain(a,b):
    """
    L'idée est de le faire récursivement.
    Grossomodo, on n'a pas besoin de connaître toute la chaîne mais seulement les caractères à l'origine du mot de passe, qui sont produits BIENNNNN avant les caractères de la chaîne finale.
    Et puis rebelote, on déplace le problème en cherchant les caractères qui produisent les caractères qui produisent le mot de passe, d'où la récursivité.
    Pour déterminer ces caractères, on commence par trouver l'étape qui produit le dernier caractère de l'intervalle recherché grâce à la résolution d'une équation du second degré (search_step).
    On distingue ensuite deux cas :
    - Si tous les caractères recherchés sont produits à la même étape, il suffit de calculer la distance entre la fin de notre intervalle et la fin de la chaîne produite à cette étape. 
    Puisque les caractères sont ajoutés dans l'ordre inverse, cette distance nous permet de retrouver les positions des caractères d'origine. 
    On applique alors récursivement l'algorithme sur ce nouvel intervalle et on inverse le résultat.
    - Si les caractères recherchés sont produits à plusieurs étapes, on découpe l'intervalle en deux parties : les caractères produits avant la dernière étape et ceux produits lors de cette dernière étape. 
    On résout alors récursivement les deux sous-problèmes et on concatène leurs résultats, en inversant celui correspondant aux caractères copiés à la dernière étape.
    Enfin, plutôt que de poursuivre la récursivité jusqu'à la seed, on fixe arbitrairement une étape seuil (1000) en dessous de laquelle l'algorithme naïf est suffisamment rapide pour résoudre directement le sous-problème.
    """
    n = search_step(b)
    if n < 1000: #valeur arbitraire mais assez petite pour résoudre rapidement
        return find_password_naive(a-1,b-a+1)
    if s + n*(n-1)//2 < a <= b <= s + n*(n+1)//2: #Si l'intervalle est dans les caractères produit par une étape
        l = s + n*(n+1)//2 - b
        return reverse(search_chain(n+l,n+l+b-a))
    else: #Sinon l'intervalle chevauche au moins deux étapes
        lg = s + n*(n-1)//2 - a + 1
        ld = b - (s + n*(n-1)//2)
        return search_chain(a,a+lg-1) + reverse(search_chain(2*n-ld,2*n-1))

def star1():
    return search_chain(pw_start,pw_start+pw_length-1)

def star2():
    return search_chain(pw_start+100000000000000, pw_start+100000000000000+pw_length-1)

print("Star 1:", star1())
print("Star 2:", star2())