#3.36

def findTenLargest(list):
    list.sort(reverse = True)
    return list[0:10]

myList = [1,3,6,5,4,9,60,2,6,7,23,5,14,11]

print(findTenLargest(myList))

Time complexity: O(n Logn)