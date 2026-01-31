
# variable no of arguments

def Addition(*No):
    print(type(No))
    print(len(No))
    ans = 0

    for i in No:
        ans = ans + i

    return ans



result = Addition(10,20,30,50,40)
print(result)


