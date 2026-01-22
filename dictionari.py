#dictionaries are used to stor data values in key:vale pair 
#key:value pair ka matlb ek key hoga ek value hoga 
#ye unordered and mutable(changeable)&dont allow duplicate key
# info = {
#     "key":"value",
#     "name" : "ankit",
#     "learnig":"coding",
#     "age":23,
#     "is-adalt":"True"
# }
# # print(type(info))
# print(info["key"])
# print(info["name"])
# print(info["learnig"])

# nested dictionaries(dictonari ke andar dictionari)
# student={
#     "name":"rahul kumar",
#     "subject":"math ,phyecs",
#     "mark":{
#         "hinde":"50",
#         "engish":"66",
#     }
# }
# print(student["mark"]["hinde"])
# print(student.keys())# kewal key valuse print karayega
# print(list(student.keys()))
# print(tuple(student.keys()))
# print(len(list(student.keys())))
# print(student.values())#kewal value print karayega 
# print(student.items())#esme key our value ayenge () me 
# print(student.get("name"))#esme jis key ko pas karte hai uska value hame deta hai

# student.update({"city":"goa"})#dictionar ke andar koyi bhi kye ya value pas kar askte hai
# print(student)

# # problam solving
# dictionary={
#     "table":{"a piece of furniture","list of facts & figures"},
#     "cat":"a small animal"
# }
# print(dictionary)

# second problam class room nided 
# dictionary={
#     "py":"python",
#     "jy":"java",
#     "js":"javascript",
#     "c":"c lang",
#     "c+":"c++"
# }
# print(dictionary)
# print(len(dictionary))

# third problam add marks empty dictinory
marks={}
X=int(input("entr the phy:"))
marks.update({"phy":X})
Y=int(input("enter the che:"))
marks.update({"che":Y})
Z=int(input("enter the math:"))
marks.update({"math":Z})
print(marks)