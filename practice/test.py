# n = int(input("Enter rows: "))

# num=1
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(num, end=" ")
#         num+=1
#     print()

# n = 4

# for i in range(1, n + 1):
#     for k in range(n - i):
#         print(" ", end=" ")

#     for j in range(1, i + 1):
#         print(j, end=" ")

#     for h in range(i - 1, 0, -1):
#         print(h, end=" ")
#     print()

n = 5

# for i in range(n, 0, -1):
#     print(" " * (n - i) + "*" * (2 * i - 1))


# 1
# 2 2
# 3 3 3
# 4 4 4 4

for i in range(1, n + 1):
    print((str(i) + " ") * i)