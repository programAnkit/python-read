#oops in python()=to map with real world scenario, we started using onject in cod this is called object oriented programming

#class & object in python()=
#class is a blueprint(blueprint ka matlb ki class ke andar kya kya fiturs hai) for creating object
#class ka name hamesa capital letter se atsart hota hai
#creating class
# class Student:   #this is a class
    # name= "ankit kumar "

#creating object(instance)
# s1=Student()     #this is a object
# print(s1.name)

#__init__ function(or constructor)
#all class have a function called _init_()which is always executed when the object is being initiated

#creating student:                        #creating object
#class Student:                            s1=Student("ankit")
#def_ _init_ _(self, fullname):              print(s1.name)
#self.name =fullname

#(self)self parametar is a refrence to the current instance to the class, and used to acces variables that belongs to the class
#self ke madad se diffrent diffrent variabal our data ko stor kar sakte hai 

#class & Instance attributes
#class.attr
#obj.attr
# class Student :
#     college_name="mviet college"   #class.attr

#     def _init_(self,name,marks):
#         self.name=name     #obj.attr >class attr
#         self.marks=marks
#         print("adding a new student in database")

# s1 = Student("rshul",92)
# print(s1.name,s1.marks)

#yadi class attr and obj attr ka value same ho higher privorati obj attr ko hi milta hai 


# Methods(class ke andar jo function hote hai unhi ko ham method kahate hai)
# class Student:

#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
    
#     def get_avg(self):
#         sum=0
#         for val in self.marks:
#             sum += val
#         print("hi",self.name,"your avg score is:",sum/3)
    
# s1=Student("tony stork",[96,97,98])
# s1.get_avg()


#Static methods(method does not use the self parameter(work at class level))
#sentex static methods
# class Student:
#     @staticmethod  #decorator
#     def college():
#         print("apna college")

# importent point of oop in python
#there are fure pilar of oops
#1. Abstraction(Hiding the implementation details of a class and only showing the essential features to the user)
# class Car:
#     def __init__(self):       #it is name of canstracter
#         self.acc=False
#         self.brk=False
#         self.clutch=False

#     def start(self):
#             self.clutch=True
#             self.acc=True

#             print("car started..")
# car1=Car()
# car1.start()

#Abstraction(Hiding the implementation details of a class and only showing the essential fetures to the user)
#(mains implementation details ko haid kar lo jaruri chije hi use ko dikhao is called abstraction )


# #2. Encapsulation(Wrapping data and function into a single unit(object) )
# class Account:
#     def __init__(self,bal,acc):
#         self.balance=bal
#         self.account_no=acc

#     # debit method
#     def debit(self,amount):
#         self.balance -= amount
#         print("rs", amount ,"was debited")
#         print("Total balens=",self.get_balance())

#     def credit(self,amount):
#         self.balance += amount
#         print("rs", amount ,"was credit")
#         print("Total balens=",self.get_balance())

#     def get_balance(self):
#      return self.balance

# acc1=Account(50000,564239)
# # print(acc1.balance)
# # print(acc1.account_no)
# acc1.debit(1000)
# acc1.credit(500)
# acc1.credit(5000)
# acc1.debit(10000)

#Lets practice (create Account class with 2 attributes-balance & account no.and create methods for debit, credit & printing the balance.)

#delet key word using
class Student:
    def __init__(self,name):
        self.name=name
s1=Student("ankit")
print(s1.name)
del s1. Name
print(s1.name)