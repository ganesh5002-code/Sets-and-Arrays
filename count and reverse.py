import array as arr
array = arr.array('i', [1, 3, 5, 3, 7, 9, 3])
print("The original array is:", str(array))

print("The number of occurences of 3 in", array, "are", str(array.count(3)))
array.reverse()
print("The reverse of", array, "is", str(array))