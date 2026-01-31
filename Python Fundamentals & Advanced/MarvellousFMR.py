CheckEven = lambda no : no%2 == 0
Increase = lambda no : no+1
add = lambda a,b : a+b

def filterX(Task , Elements):
    result = []
    for no in Elements:
        if(Task(no) == True):
            result.append(no)
    return result        

def mapX(Task , Elements):
    result = []
    for i in Elements:
        ret = Task(i)
        result.append(ret)
    return result    

def reduceX(Task , Elements):
    sum = 0
    for no in Elements:
        sum = Task(sum , no)
    return sum  