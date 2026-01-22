def fiboiter(n):
    prevNum=0
    currentNum=1
    for i in range(1,n):
        prevprevNum=prevNum                               #fiboiter is batter than fiborecure 
        prevNum=currentNum                                #fiboiter is take the time mainimam ass compar tu tha fiborecur
        currentNum=prevprevNum+prevNum                    #and memory bhi kam leta hai fiborecur se
    return currentNum
num=int(input("enter the number"))
# print(f"using recursion alue of fib({num}) is {fiborecur(num)}")
print(f"using fiboiter alue of fib({num}) is {fiboiter(num)}") 