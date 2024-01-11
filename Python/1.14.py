##1.14

def CheckSum(list):
    for i in list:
        for j in list:
            ##if the sum produces an odd 
            if (i+j)%2 == 0:
                return True
        return False

print(CheckSum([1,2,3,4,5]))