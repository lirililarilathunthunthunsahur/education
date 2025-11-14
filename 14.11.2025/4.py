n = int(input("Сколько чисел? "))
nums = []
for _ in range(n):
    x = float(input())
    nums.append(x)
print(*nums)