##Prob 1.4
def calcSquares(input):
    total=0;
    while input > 1:
        total += (input - 1) ** 2
        input -= 1
    return total;

print(calcSquares(5))



