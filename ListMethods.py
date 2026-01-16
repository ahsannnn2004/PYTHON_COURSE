# append : to add a new number in the list

matrix=[1,3,5,7,9]
matrix.append(11) 
matrix.append(9)
matrix.append(9)
print(matrix)


# insert : first write the index on which you want to add a number then
#the number that you want to add

matrix.insert(2,4) 
print(matrix)


# remove : write the item you want to remove in a list

matrix.remove(7)
print(matrix)


#pop : to remove the last time from the list.

matrix.pop()
print(matrix)


#index : to tell the index of a certain item in the list.

print(matrix.index(4))


#count : to count how many times a certain item appeared in the list.

print(matrix.count(9))


#sort : to sort all the items in the list.

matrix.sort()
print(matrix)


#copy : to make a copy of our list

print("COPY METHOD:")
print(matrix)
matrix2 = matrix.copy()
matrix.append(12)
print(matrix2)
print(matrix)  #Here we copy all the items in matrix1 into matrix2 so after that wahatever we do with
#matrix1 . matrix2 wont be affected with that


# reverse : to sort the list in the decending order

print ("REVERSE METHOD")
matrix.reverse()
print(matrix)


# clear : to clear the whole list. Output will be an empty list.

matrix.clear()
print(matrix)



