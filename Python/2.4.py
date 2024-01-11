#2.4

class Flower:
    def __init__(self, color, petals, price):
        self.color = color
        self.petals = petals
        self.price = price

    def getColor(self):
        return self.color

    def setColor(self, inputColor):
        self.color = inputColor
        
    def getPetals(self):
        return self.petals

    def setPetals(self, inputPetals):
        self.petals = inputPetals
        
    def getPrice(self):
        return self.price

    def setPrice(self, inputPrice):
        self.price = inputPrice

Poppy = Flower("Red",7,3.99)
print(Poppy.getColor())







