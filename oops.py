#private(like)attributes & method
# conceptual implementation in python
# Private attributes & methods are meant to be used only within the class and are not accessible for outside the class.
#(private attributes ko kewl class ke andar hi access kar sakte hai class ke bar nhi )
# (privet me kisi chij ko hide karne ke liye method and attribute ke samne underscor(__) laga dete hai )
#exmpal
class Person:
    __name="anonymous"

    def _hello(self):
       print("hello person!")

    def welcome(self):
        self .__hello()
        
p1=Person()
print(p1.welcome)