#set is a clection of unordered items
#Each element in the sem must be unique and immutable
#set ko bhi {} se start karte hai
#dublicat value set ke andar nhi aate hai 

# set={1,2,3,"ram","ankit"}
# set.add(4)
# set.add("twesha")
# set.remove("ram")
# # set.clear()
# set.pop()
# print(set)

set1={1,2,3,4}
set2={4,5,6,7,8}
# 2 set ko ek set me canvert karna 
print(set1.union(set2))
# 2 set me jo comman ho
print(set1.intersection(set2))
