#adding and sorting two lists
list1=list(map(int,input("Enter the lists:").split(" ")))
list2=list(map(int,input("Enter the lists:").split(" ")))
list3=list1+list2
list3.sort()
print(list3)




#swapping of elements
list1=list(map(int,input("Enter the list elements:").split(" ")))
temp=list1[0]
list1[0]=list1[-1]
list1[-1]=temp
print(list1)




#adding elements of a list to another list
l1=list(map(int,input("Enter the elements of the list:").split(" ")))
l2=[]
for i in l1:
    if i not in l2:
        l2.append(i)
print(l2)




#finding elements with odd frequency in the list
l=list(map(int,input("Enter the elements of the list:").split(" ")))
l1=[]
for i in l:
    c=l.count(i)
    if c%2!=0 and i not in l1:
        l1.append(i)
print(l1)




#sum of three smallest numbers in a list
l=list(map(int,input("Enter the elements of the list:").split(" ")))
l.sort()
print(sum(l[:3]))




#arranges the even numbers in descending order and odd numbers in ascending order
l=list(map(int,input("Enter the elements of the list:").split(" ")))
l1=[]
l2=[]
for i in l:
    if i%2==0:
        l1.append(i)
    else:
        l2.append(i)
l1.sort()
l1.reverse()
l2.sort()
l=l1+l2
print(l)





#arranges the even numbers in descending order in the front and odd numbers in ascending order in the back
l=list(map(int,input("Enter the elements of the list:").split(" ")))
l.sort()
l1=[]
for i in l:
    if i%2==0:
        l1.insert(0,i)
    else:
        l1.append(i)
print(l1)




#even or odd using bitwise operators
n=int(input("Enter a number:"))
if n&1==0:
    print(n,"is even")
else:
    print(n,"is odd")




#swapping of two numbers using bitwise operators
a=int(input("Enter the numbers:\n"))
b=int(input())
a=a+b
b=a-b
a=a-b
print(a,"a")
print(b,"b")




#swapping of numbers using bitwise operators
a=int(input("Enter the numbers:\n"))
b=int(input())
a=a^b
b=a^b
a=a^b
print(a,"a")
print(b,"b")




#xor of 1 to n
n=int(input("Enter a number:"))
def xor(n):
    if n%4==0:
       return(n)
    elif n%4==1:
       return(1)
    elif n%4==2:
       return(n+1)
    else:
       return(0)
l,r=map(int,input().split(" "))
a=xor(r)
b=xor(l-1)
print(a^b)













