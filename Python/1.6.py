##1.6

def SumOfOddSqr(input):
    total = 0
    while input > 1:
        input -= 1
        ##if input is not even
        if input % 2 != 0:
            total += input **2
    return total

print(SumOfOddSqr(5))