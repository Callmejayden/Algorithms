3.26


Give a big-Oh characterization, in terms of n,
of the running time of the example4 function

def example4(S):
    n = len(S)
    prefix = 0
    total = 0
    for j in range(n):
        prefix += S[j]
        total += prefix
    return total

time complexity is O(2n)