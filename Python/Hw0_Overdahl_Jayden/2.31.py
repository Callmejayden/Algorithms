#2.31

#from book
class Progression:

    def init (self, start=0):
        self.current = start

    def advance(self):
        self. current += 1

    def next (self):
        if self.current is None: # our convention to end a progression
            raise StopIteration( )
        else:
            answer = self. current # record current value to return
            self. advance( ) # advance to prepare for next time
            return answer # return the answer

    def print_progression(self, n):
        print(' '.join(str(next(self)) for j in range(n)))

#myProg = Progression()
#myProg.print_progression(10)

##I had trouble using the built in print_progression so i remade it

class AbsDistance(Progression):
    
    def __init__ (self, val1=2,val2=200):
        self.current = [val1,val2]


    #Append value to list that = |previous - current|
    def advance(self):
        self.current.append(abs(self.current[len(self.current)-1] - self.current[len(self.current)-2]))

    def print_progression(self,n):
        for i in range(n):
            self.advance()
        print(self.current)


absProg = AbsDistance()
absProg.print_progression(17)