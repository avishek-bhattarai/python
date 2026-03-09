#first line of codde
#print("hello world")


#  variables and constants,datatypes,input from user,etc
# a=int(input("enter the first number: "))
# b=int(input("enter the second number: "))
# print(a+b)


##about vitrual enviroment and installing packages
# import requests

# response = requests.get("https://api.github.com")
# print(response.status_code)



#testing interactive python code or ipykernel
# a=1
# print(f"The value of a is {a}")

#we also revised data types and basic math operations

#string concatination
"""
a=input("enter your first name: ")
b=input("enter your last name: ")
print("your full name is "+a+" "+b)
"""


#conditonals statements

# a=int(input("enter the first number: "))
# b=int(input("enter the second number: "))
# if a>b:
#     print(f"{a} is greater than {b}")
# elif b>a:
#     print(f"{b} is greater than {a}")
# else:
#     print(f"{a} and {b} are equal")


#loops
"""
a = "*"
for i in range(5):
    print(a)
    a += "*"
"""

"""
for j in range(1,6):
    for i in range(1,j+1):
        print(i,end=" ")
    print()
"""

#same pattern using list
"""
a=[1,2,3,4,5]
for i in range(1,6):
    for j in a[0:i]:
        print(j,end=" ")
    print()
"""

#same pattern using * function
"""
a = [1,2,3,4,5]
for i in range(1,len(a)+1):
    print(*a[:i])
"""