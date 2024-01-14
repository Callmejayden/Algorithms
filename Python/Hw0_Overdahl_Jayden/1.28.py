#1.28

def norm(v, p = 2):
    total = 0
    for num in v:
        total += num ** p
    return total ** 1/p

print(norm([1,2]))
print(norm([1,2],4))