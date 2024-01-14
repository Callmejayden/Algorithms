#1.18

myList = []
adder = 0;

for i in range(0,10):
    if len(myList)==0:
        myList.append(0)
    else:
        adder += 2
        ##last num + adder = next num
        myList.append(myList[len(myList) - 1] + adder)

print(myList)
