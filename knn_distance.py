import random

def knn_distance(arr, q, k):
    distances = [(abs(x - q), x) for x in arr]
    kth_pair = quickselect(distances, k - 1)  
    
    return kth_pair  


def quickselect(arr, k):
    if len(arr) == 1:
        return arr[0]
    
    pivot_idx = random.randint(0, len(arr) - 1)
    pivot = arr[pivot_idx]
    
    less = [x for x in arr if x[0] < pivot[0]]
    equal = [x for x in arr if x[0] == pivot[0]]
    greater = [x for x in arr if x[0] > pivot[0]]
    
    if k < len(less):
        return quickselect(less, k)
    elif k < len(less) + len(equal):
        return equal[0] 
    else:
        return quickselect(greater, k - len(less) - len(equal))

