#sum of digits using while loop
n=int(input("Enter a number:"))
sum=0
while n>0:
    d=n%10
    sum+=d
    n=n//10
print(sum)




#count of digits using while loop
n=int(input("Enter a number:"))
c=0
while n>0:
    d=n%10
    c+=1
    n=n//10
print(c)




#reverse of a number using while loop
n=int(input("Enter a number:"))
r=0
while n>0:
    d=n%10
    r=r*10+d
    n=n//10
print(r)




#bear brother problem codeforces
w1=int(input("Enter age of bear:"))
w2=int(input("Enter age of bear brother:"))
y=0
while(w1<=w2):
    w1=w1*3
    w2=w2*2
    y+=1
print(y)




#googly number
n=int(input("Enter a number:"))
sum=0
while n>0:
    d=n%10
    sum=sum+d
    n=n//10
print(sum)
for i in range(2,sum):
    if(sum%i==0):
        print("it is not a googly number")
        break
else:
    print("it is a googly number")




#armstrong number
n=int(input("Enter a number:") )
temp1=n
temp2=n
c=0
sum=0
while n>0:
    d=n%10
    c+=1
    n=n//10
while temp1>0:
    d=temp1%10
    sum=sum+d**c
    temp1=temp1//10
if(sum==temp2):
    print("it is a armstrong number")
else:
    print("it is not a armstrong number")




#neon number
n=int(input("Enter a number:"))
temp1=n
c=n**2
s=0
while c>0:
    d=c%10

    s=s+d
    c=c//10
print(s)
if(temp1==s):
    print("it is a neon number")
else:
    print("it is not a neon number")




#magic number
n=int(input("Enter a number:"))
while n>9:
    s=0
    while n>0:
        d=n%10
        s=s+d
        n=n//10
    n=s
print(s)
if(s==1):
    print("it is a magic number")
else:
    print("it is not a  magic number")




#composite number
n=int(input("Enter a number:"))
c=0
if n<=1:
    print("it is not a composite number")
for i in range(1,n+1):
    if n%i==0:
        print(i, end=" ")
        c+=1
if(c>2):
    print("it is a composite number")
else:
    print("it is not a composite number")




#perfect number
n=int(input("Enter a number:"))
s=0
for i in range(1,n):
    if n%i==0:
        s=s+i
if s==n:
    print("perfect number")
else:
    print("not a perfect number")




#niven number
n=int(input("Enter a number:"))
temp=n
s=0
while n>0:
    d=n%10
    s+=d
    n=n//10
if(temp%s==0):
    print("it is a niven number")
else:
    print("it is not a niven number")




#strong number
n=int(input("Enter a number:"))
temp=n
temp1=n
fact=1
while n>0:
    d=n%10
    fact=fact*d
    n=n//10
s=0
while fact>0:
    d=fact%10
    s+=d
    fact=fact//10
if(sum==temp1):
    print("it is a strong number")
else:
    print("it is not a strong number")




#spy number
n=int(input("Enter a number:"))
sum=0
mul=1
while n>0:
    d=n%10
    sum+=d
    mul*=d
    n=n//10
if sum==mul:
    print("spy number")
else:
    print("not a spy number")
    














    