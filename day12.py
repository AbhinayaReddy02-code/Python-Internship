#security key
# data=97739389
# s=str(abs(data))
# from collections import Counter
# cnt=Counter(s)
# print(cnt)
# repeats=sum(1 for v in cnt.values() if v>1)
# if repeats >0:
#     print(repeats)
# else:J
# print(-1)



#sum of adjacent distances
# n=22337892937422
# m=5
# s=str(n)
# d={}
# for i in s:
#     if i not in d:
#         d[i]=1
#     else:
#         d[i]+=1
# res=0
# for i in d:
#     if d[i]==m:
#         res=i
# print(res)



#sum of adjacents
# arr=[10,11,7,12,14]
# total=0
# for i in range(len(arr)-1):
#     total+=abs(arr[i]-arr[i+1])
# print(total)


#odd even online gaming
# arr=[1,4,2,6,7,8,2,9,10,11]
# l=[]
# for i in arr:
#     if i%2==0:
#         l.append(i)
# for i in arr:
#     if i%2!=0:
#         l.append(i)
# print(i)



#perfect square
areas=[79,77,54,81,48,34,25,16]
count=0
for a in areas:
    i=1
    while i*i<=a:
        if i*i==a:
            count+=1
            break
        i+=1
print(count)