with open("input.txt", encoding="utf-8") as f:
    color_sequence = f.read().strip()

def read_seq(sequence):
    dist = 0
    current_color = 0
    mapping = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}
    for color_text in sequence:
        color = mapping[color_text]
        dist += color - current_color
        if color <= current_color :
            dist += 6 
        current_color = color
    return dist

def star1():
    return read_seq(color_sequence)

print("Star 1: ",star1())

def is_smaller(x,y):
    mapping = {"r":0,"v":1,"b":2,"g":3,"y":4,"o":5}
    return mapping[x]<=mapping[y]

def swap(chain,i,j):
    x,y = min(i,j),max(i,j)
    if x==y:
        return chain
    return chain[:x] + chain[y] + chain [x+1:y] + chain[x] + chain[y+1:]
    

def partition(chain,low,high):
    pivot = chain[high]
    i = low-1

    for j in range(low,high):
        if is_smaller(chain[j], pivot):
            i += 1
            chain = swap(chain,i,j)

    return swap(chain,i+1,high), i+1

def quick_sort(chain, low = 0, high = None):
    if high is None:
        high = len(chain) - 1

    if low < high:
        chain,pivot_index = partition(chain,low,high)
        chain = quick_sort(chain, low, pivot_index-1)
        chain = quick_sort(chain, pivot_index+1, high)
    return chain

def star2():
    best_color_sequence = quick_sort(color_sequence)
    return read_seq(best_color_sequence)

print("Star 2: ",star2())
