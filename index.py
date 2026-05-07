lst = ['Apple', 'Banana', 'Cherry', 'Date', 'Elderberry']

print("Length of List:", len(lst))
print("First Element:", lst[0])
print("Last Element:", lst[-1])

lst.append('Fig')
print("Updated List:", lst)

lst.remove('Banana')
print("Updated List:", lst)

lst.sort()
print("Sorted List:", lst)

lst.reverse()
print("Reversed List:", lst)

print("Multiplication of List:", lst*2)

lst = lst[:4]
print("Sliced List:", lst)

lst.clear()
print("Updated List:", lst)