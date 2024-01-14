#2.32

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

class RootProgression(Progression):
    
    def __init__ (self, start=65536):
        self.current = float(start)

    ##Raising next value to 1/2 = sqr root
    def advance(self):
        self.current = self.current ** 1/2

    def print_progression(self,n):
        answer = [0] * n
        for i in range(n):
            #answer += str(self.iter)
            answer[i] = self.current
            self.advance()
        print(answer)


sqrProg = RootProgression()
sqrProg.print_progression(17)