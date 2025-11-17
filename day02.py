#even or odd
a=int(input())
if(a%2==0):
    print(f"{a} is even")
else:
    print(f"{a} is odd")




#fizzbuzz
num=int(input())
if(num%3==0 and num%5==0):
    print("fizzbuzz number is:", num)
elif(num%3==0):
    print("fizz number is:", num)
elif(num%5==0):
    print("buzz number is:", num)
else:
    print("not possible")
num=int(input("Enter the number:"))
if(num%7==0 or num%10==7):
    print(num, "is a buzz number")




#numbers with same first and last digit
num=int(input("Enter a number:"))
n1=num%10
n2=num//10
if n1==n2:
    print("yes")
else:
    print("no")




#greatest of three numbers
a,b,c=map(int,input("Enter three numbers:").split(" "))
if(a>b and a>c):
    print("a is greatest")
elif(b>c):
    print(" b is greatest")
else:
    print("c is greatest")




#conditional statements 
age=int(input("Enter the age:"))
if(age>18):
    print("allowed")
    if(age>=75):
        print("risk for your life")
    elif(age>=40):
        print("panic attack")
    elif(age>=25):
        print("do not make nonsense")
    else:
        print("do not scream")
else
    print("not allowed")




#watermelon problem codeforces
w=int(input("enter the weight:"))
if(w>2 and w%2==0):
    x=w//2
    if(x==0):
        print(x,x)
    else:
        print(x-1,x+1)
else:
    print("no")




#elephant problem codeforces
x=int(input("enter the position:"))
if(x%5==0):
    print(x//5)
else:
    print(x // 5 + 1)
    



#even numbers in a range using for loop
for i in range(50,101,2):
    print(i,end=" ")




#prime number or not using for loop
num=int(input("Enter a number:"))
for i in range(2,num):
    if num%i==0:
        print("not prime")
        break
else:
        print("prime")




#count of prime numbers in a range using for loop
n=int(input("Enter a number:"))
count=0
for i in range(2,n):
    if n%i==0:
        break
else:
    count+=1
print(count)




#count using functions
def isprime(n):
    for i in range(2,(n/2)+1):
        if n%i==0:
            return False
    return True
l=int(input())
r=int(input())
c=0
for i in range(l,r+1):
    if isprime(i):
        c+=1
print(c)




#police problem codeforces
event=list(map(int,input().split(" ")))
pol=0
cases=0
for i in event:
    if i==-1:
        if pol>0:
            pol-=1
        else:
            cases+=1
    else:
        pol+=i
print(cases)

      