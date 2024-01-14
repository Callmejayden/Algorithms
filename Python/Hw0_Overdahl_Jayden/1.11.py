#1.11

myList = [];
for x in range(0,9):
    if len(myList) == 0:
        myList.append(1)
    else:
        myList.append(myList[x-1]*2)

print(myList)