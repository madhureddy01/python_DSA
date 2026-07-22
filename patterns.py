#square pattern
# n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end=" ")
#     print()

# n=5
# for i in range(n):
#     print("*",end=" ")

#right angled triangle
# n=5
# for i in range(n):
#     for j in range(i+1):
#          print("*",end=" ")
#     print()

#inverted right angled triangle
# n=5
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

#diamond pattern(right angled triangle+inverted right angled triangle)
# n=5
# for i in range(n):#i=0
#     for j in range(n-i-1):# 4 spaces
#             print(" ",end="")
#     for j in range(2*i+1):#1 star again i=1 repeat the process
#         print("*",end="")
#     print()
# for i in range(n-2,-1,-1):#i=3
#     for j in range(n-i-1):#1 space
#         print(" ",end="")
#     for j in range(2*i+1):#7 star again i=2 repeat the process
#         print("*",end="")
#     print()
#how many rows
#how many spaces
#how many stars

#armstrong number
# n=int(input("enter a number:"))
# sum=0#0 used in addition and 1 is used in mutliplication initially
# temp=n
# while temp>0:
#     digit=temp%10
#     sum+=digit**3
#     temp//=10
# if sum==n:
#     print(n,"is an Armstrong Number")
# else:
#     print(n,"is not an Armstrong Number")

#hollow square pattern
# n=5
# for i in range(n):
#     for j in range(n):
#         if i == 0 or i == n-1 or j == 0 or j == n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

#*********************imp
#pascal patterns

# n = 5
# for i in range(n):
#     num = 1
#     print(" " * (n - i), end="")
#     for j in range(i + 1):
#         print(num, end=" ")
#         num = num * (i - j) // (j + 1)
#     print()