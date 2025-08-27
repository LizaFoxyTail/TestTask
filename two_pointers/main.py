def remove_num(arr):
    result = []              
    for i in range(len(arr)): 
        if arr[i] not in result:  
            result.append(arr[i])
    return result

print(remove_num([1, 1, 1, 2, 2, 3, 3, 3, 3]))