count = {}
N = 0
with open("input.txt", encoding = "utf-8") as f:
    for line in f:
        n = int(line.strip())
        N += 1
        count[n] = count.get(n,0) + 1


def translate(list3,i,val,o):
    # o pour orientation
    # o = +1 => translation vers la gauche
    # o = -1 => translation vers la droite

    k = 1 - o
    while -1 < k+o < 3 and k != i :
        list3[k] = list3[k+o]
        k += o
    list3[i] = val
    return list3 

def star1():
    max3 = [(-1,-1),(-1,-1),(-1,-1)]

    for n,c in count.items():
        for i in range(2,-1,-1):
            _,c2 = max3[i]
            if c > c2:
                max3 = translate(max3,i,(n,c),1)
                break
    return(max3[0][0]*max3[1][0]*max3[2][0])

    
def star2():
    min3 = [(-1,N+1),(-1,N+1),(-1,N+1)]

    for n,c in count.items():
        for i in range(3):
            _,c2 = min3[i]
            if c < c2:
                min3 = translate(min3,i,(n,c),-1)
                break
    return(min3[0][0]*min3[1][0]*min3[2][0])

print("Star1 :", star1())
print("Star2 :", star2())