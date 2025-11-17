# class bikes:
#     def __init__(self, name, cc, m, cost):
#         self.name = name
#         self.cc = cc
#         self.m = m
#         self.cost = cost
#     def performance(self):
#         print("abt bikes:", self.name, self.cc, self.m, self.cost)
# gt = bikes("GT", 650, 12, 4)
# duke = bikes("duke", 390, 30, 2)
# gt.performance()
# duke.performance()



# class bikes:
#     def perf(self):
#         print("gt", "650cc", 15, 4)
# gt = bikes()
# duke = bikes()
# gt.perf()
# duke.perf()


# class cars:
#     wheels = 4
#     def __init__(self, mil, car):
#         self.mil = mil
#         self.car = car
#     def get_mil(self):
#         return c1.mil
#     def set_mil(self):
#         c1.mil = 12
#     def info():
#         print("hi hello")
#     def infor(cls):
#         return cls.wheels
# print(cars.info())
# c1 = cars(10, "BMW")
# c2 = cars(15, "audi")
# c1.wheels = 9
# print(c1.mil)
# print(c1.wheels)
# print(c2.wheels)
# print(c1.get_mil())
# print(c1.get_mil())
# print(c1.mil)


# class pycharm:
#     def execute(self):
#         print("compiling")
#         print("running")
# class myeditor:
#     def execute(self):
#         print("debugging")
#         print("printing error")
#         print("compiling")
#         print("running")
# class laptop:
#     def code(self, ide):
#         ide.execute()
# ide = pycharm()
# lap1 = laptop()
# lap1.code(ide)


# class student:
#     def __gt__(self, other):
#         return True
#         else:
#             return False
# s1 = student(59, 65)
# s2 = student(67, 85)
# s3=s1+s2
# print(s3.m1)
# print(s3.m2)
# if s1 > s2:
#     print("s1 is having more marks than s2")
# else:
#     print("s2 is having more marks than s1")
    

# class math:
#     def add(self, a=0, b=0, c=0):
#         return a + b + c
# m = math()
# print(m.add(1, 2))
# print(m.add(1, 2, 3))
# print(m.add())


# class Animal:
#     def sound(self):
#         return "Animals make different sounds"
# class Dog(Animal):
#     def sound(self):
#         return "dog barks"
# d = Dog()
# print(d.sound())


# class Animal:
#     def sound(self):
#         return "Animals make different sounds"
# class Dog(Animal):
#     def s(self):
#         return "dog barks"
# d = Dog()
# print(d.sound())
# print(d.s())



# class engine:
#     def engine_info(self):
#         return "this is an engine"
# class wheels:
#     def wheels_info(self):
#         return "car has 4 wheels"
# class car(engine, wheels):
#     def car_info(self):
#         return "this is a car"
# c = car()
# print(c.engine_info())
# print(c.wheels_info()) 
# print(c.car_info())



# class Animal:
#     def species(self):
#         return "this is a animal"
# class mammal(Animal):
#     def category(self):
#         return "this is a animal"
# class human(mammal):
#     def speak(self):
#         return "humans can speak"
# h = human()
# print(h.species())
# print(h.category())
# print(h.speak())


# class vehicle:
#     def fuel_type(self):
#         return "vehicles can use petrol, diesel and LPG"
# class car(vehicle):
#     def type(self):
#         return "car is a 4-wheeler"
# class bike(vehicle):
#     def type(self):
#         return "bike is a 2 wheeler"
# c = car()
# b = bike()
# print(c.fuel_type())
# print(c.type())
# print(b.type())




#hybrid inheritance
# class a:
#     def display(self):
#         print("display from a class")
# class b(a):
#     def display(self):
#         print("display from b class")
# class c:
#     def show(self):
#         print("hi from c class")
# class d(b, c):
#     def display(self):
#         print("display from d class")
# d1 = d()
# d1.display()
# d1.show()
# print(d.mro())



# from abstract_class import vehicle
# class bike(vehicle):
#     def __init__(self, n, color):
#         super().__init__(n)
#         self.color = color
#     def start(self):
#         print("start with kick")
# class scooty(vehicle):
#     def start(self):
#         print("self start")
# class car(vehicle):
#     def __init__(self, n, x):
#         super.__init__(n)
#         self.no_of_gears=6


# from abstractio_example import *
# bike = Bike(2, "black")
# bike.start()
# scooty = scooty(2)
# scooty.start()

# from abc import abc, abstractmethod
# class vehicle(abc):
#     def __init__(self, n):
#         self.no_of_tyres = n
#     def start(self):
#         pass
#     def manfac(self):
#         pass
#     def display(self):
#         print("hi i am calling from vehicle class")




#linear search
# arr = [1, 2, 3, 4, 5, 6]
# key=int(input("Enter the key:"))
# for i in range(0,len(arr)):
#     if arr[i] == key:
#         print("element is found at index", i)
#         break
# else:
#     print("element is not found")
        

# def search(list1, key):
#     for i in range(len(list1)):
#         if key == list1[i]:
#             print("key is found at index", i)
#             break
#     else:
#         print("key not found")
# list1 = [1, 2, 3, 4, 5, 6, 7, 8]
# key = int(input("Enter the key:"))
# search(list1,key)




#binary search
# arr = [1, 2, 5, 7, 8, 3, 4]
# key =7
# low = 0
# high = len(arr)-1
# res=-1
# while low <= high:
#     mid = (low + high) // 2
#     if arr[mid] == key:
#         print("Key is found at index", mid)
#         break
#     elif key > arr[mid]:
#         low = mid + 1
#     else:
#         high = mid - 1



# #first occurence of an element
# def binary_search(list1, n, target):
#     low = 0
#     high = n - 1
#     result = -1
#     while low <= high:
#         mid = (low + high) // 2
#         if target == list1[mid]:
#             result = mid
#             high = mid - 1
#         elif target < list1[mid]:
#             high = mid - 1
#         else:
#             low = mid + 1
#     return result
# list1 = [1, 2, 2, 4, 4, 5]
# target = 4
# n = len(list1) - 1
# print(binary_search(list1,n,target))



#finding minimum element
# arr = [2, 3, 4, 1, 2, 3]
# low,high=0,len(arr)-1
# while low < high:
#     mid=(low+high)//2
#     if arr[mid] > arr[high]:
#         low=mid+1
#     else:
#         high = mid
# print(arr[low])



#peak element:element that is greater than its neighbours
arr = [2, 1, 3, 4, 5, 6]
low, high = 0, len(arr)-1
while low < high:
    mid = (low + high) // 2
    if arr[mid] < arr[mid + 1]:
        low = mid + 1
    else:
        high = mid
print(low)
    


        





        