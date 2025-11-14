# Sets
collection= {1,2,3,4,"Hello","World",4,3,4}

print(collection)
print(type(collection))
print(len(collection)) #total number of items

#empty set
empty_set= set()
print(empty_set)

# Sets Methods

empty_set.add(3)
empty_set.add(5)
empty_set.add(7)
empty_set.add(6)
print(empty_set)

empty_set.remove(3)
print(empty_set)

empty_set.pop()
print(empty_set)

empty_set.clear()
print(empty_set)

print(empty_set.union(collection))

print(empty_set.intersection(collection))
