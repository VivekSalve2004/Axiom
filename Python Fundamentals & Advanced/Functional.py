
print("Demonstration of Functional")

add = lambda no1,no2 : no1+no2  # function object

sub = lambda no1,no2 : no1-no2

print("Enter first number ")
no1 = int(input())

print("Enter Second number ")
no2 = int(input())

ret = add(no1,no2)
print("Addition is : ",ret)

ret = sub(no1,no2)
print("Subtraction is : ",ret)

