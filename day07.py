#returning the longest palindrome
# # s = 'abba'
# m = 0
# for c in range(len(s)):
#     l, r = c, c
#     while l >= 0 and r < len(s) and s[l] == s[r]:
#         m = max(m, r - l + 1)
#         l -= 1
#         r += 1
#     l, r = c, c + 1
#     while l >= 0 and r < len(s) and s[l] == s[r]:
#         m = max(m, r - l + 1)
#         l -= 1
#         r += 1
# print(m)




#square of a number using functions
# def sq(n):
#     res = n * n
#     print(res)
# a = int(input())
# sq(a)



#sum of two numbers using lambd
# sum = lambda a, b: a+b
# n=int(input())
# m=int(input())
# res=sum(n, m)
# print(res)



#square of a number using lambda
# sq = lambda n: n * n
# n=int(input())
# res = sq(n)
# print(res)
    


#printing even numbers with functions
# def even(n):
#     return n % 2==0
# nums = [1, 2, 3, 4, 5]
# res = list(filter(even, nums))
# print(res)


# nums =[1,2,3,4,5]
# even = list(filter(lambda n: n % 2 == 0, nums))
# print(even)


# def update(n):
#     return n * 2
# nums = [1, 2, 3, 4, 5, 6]
# evens = list(filter(lambda n: n % 2 == 0, nums))
# doubles =list( map(update, evens))
# print(doubles)


# nums = [1,2,3,4,5,6,7,8]
# evens = list(filter(lambda n: n % 2 == 0, nums))
# doubles = list(map(lambda n: n * 2, evens))
# print(doubles)


# from functools import reduce
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9,10]
# evens = list(filter(lambda n: n % 2 == 0, nums))
# doubles = list(map(lambda n: n * 2, evens))
# num = reduce(lambda a, b: a + b, doubles)
# print(doubles)
# print(num)



#sum of two numbers
# def soe(a, b):
#     print(a + b)
# n = int(input())
# m = int(input())
# soe(n,m)



#even or odd using functions
# def evenorodd(n):
#     if n % 2 == 0:
#         print("even")
#     else:
#         print("odd")
# m = int(input())
# evenorodd(m)



#prime or not using functions
# def prime(n):
#     if n == 1:
#         print("neither prime nor composite")
#     else:
#         for i in range(2, n):
#             if n % i == 0:
#                 print("not prime")
#                 break
#             else:
#                 print("prime")
#                 break
# m = int(input("Enter a number:"))
# prime(m)



#cubes of numbers using functions
# def cube(n):
#     res = n ** 3
#     print(res)
# a = int(input("Enter a number:"))
# cube(a)



# #greatest among three numbers
# def greatest(a, b, c):
#     if a > b and a > c:
#         print("a is greatest")
#     elif b > c:
#         print("b is greatest")
#     else:
#         print("c is greatest")
# greatest(2,8,1)



#head recursion:function is called, then printed(1 to n)
# def nums(n):
#     if n == 0:
#         return
#     nums(n - 1)
#     print(n, end=" ")
# n = int(input())
# nums(n)


#printing numbers from n to 1
# def nums(n):
#     if n == 0:
#         return
#     print(n, end=" ")
#     nums(n - 1)
# n = int(input())
# nums(n)



# def nums(n):
#     if n == 0:
#         return
#     print(n, end=" ")
#     nums(n - 1)
#     if n!=1:
#         print(n, end=" ")
# n = int(input())
# nums(n)



#factorial
# def fact(n):
#     if n == 0 or n==1:
#         return 1
#     else:
#         return n * fact(n - 1)
# n = int(input())
# print(fact(n))



#reversing a number
# def rev_num(n, rev=0):
#     if n == 0:
#         return rev
#     return rev_num(n//10,rev*10+n%10)
# a= int(input("Enter a number:"))
# print(rev_num(a))




#palindrome using recursion
# def is_palindrome(n, rev=0, temp=None):
#     if temp is None:
#         temp = n
#     if n == 0:
#         return temp == rev
#     return is_palindrome(n // 10, rev * 10 + n % 10, temp)
# num = int(input())
# print(is_palindrome(num))



#perfect square
# def sq(n,i=0):
#     if i * i == n:
#         return True
#     if i * i > n:
#         return False
#     return sq(n,i+1)
# n = int(input())
# print(sq(n))



    





