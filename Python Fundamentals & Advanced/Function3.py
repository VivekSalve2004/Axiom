
def calc(No1 , No2):
    Ans = 0
    Ans = No1 + No2
    ans2 = No1 - No2
    ans3 = No1 * No2
    return Ans,ans2,ans3

n = int(input("Enter first no : "))   # type-Casting from str to int type

m = int(input("Enter second no : "))    # Global variable

a,b,c = calc(n,m)

print("Addition is : ",a)
print("Subtraction is : ",b)
print("Multiplication is : ",c)




































