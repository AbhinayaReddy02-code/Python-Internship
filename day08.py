#power of a number
# def p(a, b):
#     if b == 0:
#         return 1
#     return a * p(a, b - 1)
# a, b = map(int,input().split())
# print (p(a,b))


#reduce the number to 1
# def fun(n):
#     if n == 1:
#         return 0
#     elif n % 2 == 0:
#         return 1 + fun(n // 2)
#     else:
#         return 1 + min(fun(n - 1), fun(n + 1))
# n = int(input("Enter the number:"))
# print(fun(n))


s="ab*c**def"
stack = []
for i in s:
    if i.isalpha():
        stack.append(i)
    elif i == "*" :
        stack.pop()
print(stack)