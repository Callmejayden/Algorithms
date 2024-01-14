3.27


Give a big-Oh characterization, in terms of n,
of the running time of the example5 function

def example5(A, B): # assume that A and B have equal length
    n = len(A)
    count = 0
    for i in range(n): # loop from 0 to n-1
        total = 0
        for j in range(n): # loop from 0 to n-1
            for k in range(1+j): # loop from 0 to j
                total += A[k]
        if B[i] == total:
        count += 1
    return count

example5 is O(n^3)