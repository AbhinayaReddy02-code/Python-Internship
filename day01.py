#number triangle
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print("\n")


    

#inverse right angled triangle
 n=int(input())
 for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i):
        print("*",end=" ")
    print("")

n=int(input())
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print("\n")




n=int(input())
for i in range(n,0,-1):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(i):
        print("*",end=" ")
    print("")

n=int(input())
for i in range(n,0,-1):
    print((n-i)*" ",end=" ")
    print(i * "*")
    



#right angled star pattern
a=int(input())
for i in range(1,a+1):
    for j in range(i):
        print("*",end=" ")
    print("")




#right angled trinagle
n=int(input())
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print("\n")




#square pattern
n=int(input())
for i in range(1,n+1):
    print("* "*n)