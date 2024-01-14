#2.25

class Vector:

    def __init__ (self, coords):
        self. coords = coords

    def len (self):
        return len(self. coords)

    def getitem (self, j):
        return self. coords[j]

    def setitem (self, j, val):
        self. coords[j] = val

    def add (self, other):
        if len(self) != len(other): # relies on len method
            raise ValueError( "dimensions must agree" )
        result = Vector(len(self)) # start with vector of zeros
        for j in range(len(self)):
            result[j] = self[j] + other[j]
        return result

    def eq (self, other):
        return self. coords == other. coords

    def ne (self, other):
         return not self == other # rely on existing eq definition

    def __mul__(self,mult):
        #Multiply by int val
        if(type(mult) is int):
            for i in range(len(self.coords)):
                self.coords[i] *= mult
        #Dot Product with Scaler list val
        elif (type(mult) is list):
            #selects smaller length as range to avoid Error
            for i in range(min(len(self.coords),len(mult))):
                self.coords[i] *= mult[i]

        return self. coords


## __mul__ method implemented as scaler and as num Products

line = Vector([1,3,4])

print(line.__mul__([2,4,6]))
print(line.__mul__(3))
