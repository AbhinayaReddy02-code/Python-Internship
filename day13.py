#bingo lottery game
# values = [-10, -7, -3, 4, 2]
# values.sort()
# prod1 = values[-1] + values[-2]
# prod2 = values[0] + values[1]
# if prod2>prod1:
#     print(values[0]+values[1])
# else:
#     print(values[-1] + values[-2])



# ch='w'
# k=3
# str1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# str2 = "abcdefghijklmnopqrstuvwxyz"
# if ch in str1:
#     idx = str1.index(ch)
#     out=str1[(idx+k)%26]
# elif ch in str2:
#     idx = str2.index(ch)
#     out=str2[(idx+k)%26]
# else:
#     out = ch
# print(out)



# pooled cab service:
# a,b=30,50
# l=[29,38,12,48,39,55]
# for i in l:
#     if a<=i and b>=i:
#         print(i,end=" ")



# kth shortest processing queue:
# n,a=7,4
# l=[9 ,-3, 8, -6, -7, 18, 10]
# l.sort()
# print(l[a])
# print(l)



# Adjmat = [[0, 1, 0, 0, 0, 0],
# [0, 0, 0, 1, 1, 0, 0],
# [1, 0, 0, 0, 0, 0, 0],
# [0, 0, 1, 0, 0, 0, 1],
# [0, 0, 0, 0, 1, 0, 0],
# [0, 0, 0, 1, 0, 0, 0],
# [0, 0, 0, 0, 0, 0, 0]]



# from collections import defaultdict
# edges=[['A','B'],['B','D'],['A','C'],['C','E'],['E','F']]
# adj_list=defaultdict(list)
# for u,v in edges:
#     adj_list[u].append(v)
#     adj_list[v].append(v)
# print(adj_list)


#graph (bfs,dfs)
from collections import defaultdict
edges=[['A','B'],['B','D'],['A','C'],['C','E'],['E','F']]
adj_list=defaultdict(list)
for u,v in edges:
    adj_list[u].append(v)
    adj_list[v].append(v)
print(adj_list)

def BFS(graph,start):
    visited=set()
    q=[start]
    while q:
        n=q.pop(0)
        if n not in visited:
            print(n,end=" ")
            visited.add(n)
            q.extend(graph[n])
def dfs(graph,n,visited=set()):
    if n not in visited:
        print(n,end=" ")
        visited.add(n)
        for i in graph[n]:
            dfs(graph,i,visited)
graph={
        'A':['B','C'],
        'B':['A','B','E'],
        'C':['A','F'],
        'D':['B'],
        'E':['B','F'],
        'F':['C','E']
}
BFS(graph,'A')
print()
dfs(graph,'A')


















