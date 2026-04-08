#write  a code to check give word is plaindrome or not



arr = [121, 345, 44, 22, 678, 11]
# print(sorted([x for x in arr if str(x)==str(x)[::-1]]))
print(([x for x in arr if str(x)!=str(x)[::-1]]))