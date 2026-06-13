#Simple Calculater By Samadhan....
'''Algorithm
1.create 4 functions(like add,subtract,multiply and divide)
2.Take 2 valuse from user
3.Take choise from user
4.give the choice of function for which operation are performe
'''
print("Welcome to Simple Calculater............")
def Add(a,b):
    return a+b
def Subtract(a,b):
    return a-b
def Multiply(a,b):
    return a*b
def Divide(a,b):
    return a/b

a=int(input("Enter the first number"))
b=int(input("Enter the second number"))
choice=int(input("Enter your choice"))

if choice==1:
    print(Add(a,b))
elif choice==2:
    print(Subtract(a,b))
elif choice==3:
    print(Multiply(a,b))
elif choice==4:
    print(Divide(a,b))
else:
    print("Invalid Choice")

