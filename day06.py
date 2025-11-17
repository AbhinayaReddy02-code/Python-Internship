#count of digits and alphabets in a string
# s=input()
# ca=0
# cd=0
# for i in s:
#     if i.isalpha():
#         ca+=1
#     if i.isdigit():
#         cd+=1
# print(ca,cd)



#count of vowels and consonants
# s=input("Enter a string:")
# cv=0
# cc=0
# v='aeiouAEIOU'
# for i in s:
#     if i in v:
#         cv+=1
#     if i not in v:
#         cc+=1
# print(cv,cc)


#replacing space with hyphen
# s="hi hello"
# s=s.replace(" ","-")
# print(s)

# s=input("Enter a string:")
# s1=""
# for i in s:
#     if i==" ":
#         s1+="-"
#     else:
#         s1+=i
# print(s1)



#capitalize first letter of each word
# s=input()
# s=s.title()
# print(s)

# s=input()
# l=s.split()
# res=""
# for i in l:
#     cap=i[0].upper()+i[1:]
#     res+=cap
#     res+=" "
# print(res)



#reversing a string
# s=input("Enter a string:")
# s1=" "
# for i in range(len(s)-1,-1,-1):
#     s1=s1+s[i]
# print(s1)



#length of longest word in a string
# s=input("Enter a string:")
# l=s.split()
# length=0
# word=""
# for i in l:
#     if len(i)>length:
#         length=len(i)
#         word=i
# print(length,word)



#palindrome
# s=input("Enter a string:")
# if s==s[::-1]:
#     print("palindrome")
# else:
#     print("not a palindrome")



#removing duplicates
# s=input("Enter a string:")
# s1=""
# for i in s:
#     if i not in s1:
#         s1+=i
# print(s1)



#most repeated character
# s=input("Enter a string:")
# s1={}
# for i in s:
#     if i not in s1:
#         s1[i]=1
#     else:
#         s1[i]+=1
# m=max(s1.values())
# for i in s1:
#     if s1[i]==m:
#         print(i)


#password validation
# p=input("Enter a password:")
# lc,uc,sp,dc,cc=1,1,1,1,0
# sp_c=0
# fc=0
# c=0
# l=len(p)
# if not l>=6 and l<22:
#     c=1
# for i in range(l):
#     if p[i].islower():
#         lc=0
#     if p[i].isupper():
#         uc=0
#     if p[i].isdigit():
#         dc=0
#     if p[i] in "!@#$%^&*":
#         sp_c+=1
#     if sp_c>=2:
#         sp=0
#     if i+l<l and p[i]==p[i+1]:
#         cc=1
# fc+=uc+lc+dc+sp+cc+c
# print(fc)



#valid palindrome
# s=input("Enter a string:")
# i,j=0,len(s)-1
# while i<=j:
#     if s[i]!=s[j]:
#         print(False)
#         break
#     i+=1
#     j-=1
# else:
#     print(True)


s=input("Enter a string:")
i,j=0,len(s)-1
    while i<=j:
        if s[i].isalnum() and s[j].isalnum():
            if s[i]!=s[j]:
                print(False)
                    break
            i+=1
            j-=1
        else:
            if not s[i].isalnum():
                i+=1
            if not s[i].isalnum():
                j-=1
print(True)






