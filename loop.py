#loop are used to repeat instruction
#while codition
# i=1
# while i<=100:
#     print(i)
#     i+=1

# i=100
# while i>=1:
#     print(i)
#     i-=1

# n=int(input("enter the number:"))
# i=3
# while i<=10:
#     print(n*i)
#     i+=1

# num=[1,4,9,16,25,36,49,64,81,100]
# idx=0
# while idx<len(num):
#     print(num[idx])
#     idx+=1

# num=(1,4,9,16,25,36,49,64,81,100,36,24,36)
# i=36
# x=0 #initialization
# while x<len(num):
#     if(num[x]==i):
#        print("found at idx=",x)
#     else:
#         print("finding=")
#     x+=1

#for loop 
#loop are used to sequential traversal.for traversing list,string,tuples etc
#for el in list:
    #some work 
# nums=[1,2,5,4,3,4,3,5,9,6]

# for val in nums:
#     if(val==3):
#        print(3)
#        break
#     #    continue
#     print(val)
# else:
#     print("ankit")

# first question
# num=[1,4,9,16,25,36,49,64,81,100,25]
# # for val in num:
# #     print(val)

#second question
# num=[1,4,9,16,25,36,49,64,81,100,25]
# x=25
# idx= 0
# for val in num:
#     if(val==x):
#       print("num =",idx)
#       break
#     idx += 1

#range()=Range fuction returns a sequence of number,string,for 0 by default and increment by 1(by default),and stop for spescified number 
#range(start,stop,step)
# for el in range(5):
#     print(el)
# for el in range(1,5):
#     print(el)
# for el in range(1,5,2):
#     print(el)

#question
# for i in range(1,101,1):
#     print(i)

#second question
# for i in range(100,0,-1):
#     print(i)

#third question
# num=int(input("enter the number"))
# for i in range(1,11):
#     print(num*i)

#pass stetment()=pass is a numl satetment that does not nothing.It is a place holder for future code.
# pass matlb khali usme kuch work nhi karta hai 
# for el in range(10):
    # pass

# for i in range(1,3,3):
#     pass
# print("ankit ji ")

#qusetion
# n=5
# sum=0
# for i in range(1,n+1):
#     sum+=i
#     print(sum)
# print("total sum number",sum)

#factorial number 
# n=5
# fac=1
# i=1
# while i<=n:
#     fac*=i
#     i+=1
#     print("factoril number=",fac)
# print("factoril total number=",fac)

n=5
fac=1
for i in range(1,n+1):
    fac*=i
    print("fact number",fac)