#Bubble sort
# a = [2, 6, 2, 3, 8, 9, 1]
# for i in range(len(a)):
#     for j in range(len(a)-i-1):
#         if a[j] > a[j + 1]:
#             temp = a[j]
#             a[j] = a[j + 1]
#             a[j + 1] = temp
# print(a)




#selection sort
# arr = [9, 7, 8, 5, 6, 4, 3, 2, 7]
# n=len(arr)
# for i in range(n):
#     min_idx=i
#     for j in range(i + 1,n):
#         if arr[j]<arr[min_idx]:
#             min_idx = j
#     arr[i],arr[min_idx]=arr[min_idx],arr[i]
# print(arr)




#insertion sort
# arr = [5, 2, 8, 7, 6, 5]
# n = len(arr)
# for i in range(1, n):
#     key = arr[i]
#     j = i - 1
#     while j >= 0 and arr[j] > key:
#         arr[j + 1] = arr[j]
#         j -= 1
#     arr[j + 1] = key
# print(arr)




#quick sort
# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     pivot = arr[0]
#     left = [x for x in arr[1:] if x <= pivot]
#     right =[x for x in arr[1:] if x > pivot]
#     return quick_sort(left) + [pivot] + quick_sort(right)
# arr = [6, 7, 3, 4, 1, 2]
# print(quick_sort(arr))




#merge sort
# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr
#     mid = len(arr) // 2
#     left = merge_sort(arr[:mid])
#     right = merge_sort(arr[mid:])
#     return merge(left, right)
# def merge(left, right):
#     result = []
#     i = j = 0
#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             result.append(left[i])
#             i += 1
#         else:
#             result.append(right[j])
#             j += 1
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
# arr = [4, 5, 3, 2, 8, 9, 1]
# print(merge_sort(arr))




# class node:
#     def _init_(self,data):
#         self.data=data
#         self.next=None
# class SLL:
#     def _init_(Self):
#         Self.head=None
# n1=Node(5)
# sll=SLL()
# sll.head=n1
# n2=Node(10)
# n1.next=n2
# n3=Node






# #single ll
# class SLL:
#     def Insert_at_end(self,data):
#         print()
#         new1=Node(data)
#         if self.head is None:
#             self.head=new1
#         else:
#             temp=self.head
#             while temp.next1!=None:
#                 temp=temp.next
#             temp.next=new1





#Linked list
# class Node:
#     def _init_(self, data):
#         self.data = data
#         self.next = None
# head = Node(10)
# head.next = Node(20)
# head.next.next = Node(30)
# temp = head
# while temp:
#     print(temp.data, end=" -> ")
#     temp = temp.next
# print("None")
# class Node:
#     def _init_(self, data):
#         self.data = data
#         self.next = None

# class SLL:
#     def _init_(self):
#         self.head = None

#     def Insert_at_begin(self, data):
#         new = Node(data)
#         if self.head is None:
#             self.head = new
#         else:
#             new.next = self.head
#             self.head = new

#     def Insert_at_end(self, data):
#         new = Node(data)
#         if self.head is None:
#             self.head = new
#         else:
#             temp = self.head
#             while temp.next:
#                 temp = temp.next
#             temp.next = new

#     def Insert_at_specific(self, data, pos):
#         new = Node(data)
#         temp = self.head
#         for i in range(1, pos-1):
#             temp = temp.next
#         new.next = temp.next
#         temp.next = new

#     def Traversal(self):
#         if self.head is None:
#             print("empty")
#         else:
#             temp = self.head
#             while temp:
#                 print(temp.data, end="->")
#                 temp = temp.next
#             print("None")
# n1 = Node(5)
# sll = SLL()
# sll.head = n1
# n2 = Node(10)
# n1.next = n2
# n3 = Node(15)
# n2.next = n3   

# sll.Traversal()

# sll.Insert_at_begin(2)
# sll.Traversal()

# sll.Insert_at_end(20)
# sll.Traversal()

# sll.Insert_at_specific(8, 3)
# sll.Traversal()