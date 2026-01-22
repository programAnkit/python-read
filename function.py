#function=block of statements that perform a specific task
#function ek block of code hai jo ek input leta hai our output retiurn kar ke de deta hai
#function ki wajah  se redendency ghat (cam) ho jata hai or  reudebility bash jati hai

#dec func_name(parom1,parom2):
#return(work)

#calc_sum(arg1,arg2)   ;function call ;two argument 

#function two type ka hota hai (1)bulit in function(2)user defined function
#bulit in function[print(),len(),type(),range()]
#user deffine functio (use ke dowara diya gaya)

#function definition
# def calc_sum(a,b):  #a,b ko parameters bolte hai 
#     return(a+b)
# function call  bolte hai niche ke kam ko ; jo number dete hai arguments bolte hai
#argument me diya gaya vlue hi parametar me store hota hai 
# sum=calc_sum(1,2)
# print(sum)

#prectice question
#print the lenth of list
# num=[1,2,3,6,5,2,2,56,2,236]
# def print_len(list):
#     print(len(list))
# print_len(num)

#fectorial value
# def cal_fact(n):
#     fact=1
#     for i in  range(1,n+1):
#         fact*=i
#         print(fact)
# cal_fact(5)

# def converter(usd_val):
#     inr_val=usd_val*83
#     print(inr_val,"rupes to",usd_val,"INR")

# converter(10000)

def call_num(n):
   if(n%2==0):
    print("even number")
   else:
    print("odd")
call_num(8)