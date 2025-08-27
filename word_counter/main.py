def two_numbers_sum(num, target):
    for i in range(len(num)-1):
        for j in range(i+1, len(num)):
            if num[i] + num[j] == target:
                print(f"{num[i]} + {num[j]} = {target}")

num = [1,2,5,6,7,8]
target = 11
result = two_numbers_sum(num, target)