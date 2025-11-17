#removes the element at a given index in a tuple
t=tuple(map(int,input("Enter the tuple:").split(" ")))
i=int(input("Enter the index:"))
s=t[:i]+t[i+1:]
print(s)




#creates a set of odd numbers
res={s for s in [1,2,3] if s%2}
print(res)



#converts student marks into grades and stores them in a dictionry
student_marks={
    'sita':95,
    'aakash':80,
    'anvesh':56,
    'honey':41,
    'mallesh':15,
    'arjun':54,
    'mani':29
}
grades={}
for i in student_marks:
    marks=student_marks[i]
    if marks>90:
        grades[i]='A+'
    elif marks>80:
        grades[i]='A'
    elif marks>70:
        grades[i]='B+'
    elif marks>60:
        grades[i]='B'
    elif marks>50:
        grades[i]='C+'
    elif marks>40:
        grades[i]='C'
    else:
        grades[i]='D'
print(grades)
    

    



