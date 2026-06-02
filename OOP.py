class transport:
    def __init__(self, name, size, model):
        self.name = name
        self.size = size
        self.model = model

class car(transport):

    def drive(self):
        pass

    def signature(self):
        print("Just buy a car")

class motor(transport):


    def drive(self):
        pass

    def signature(self):
        print("Just buy a motor")


lambor = car("lamborghini",30,"race")
print(lambor.name,lambor.size,lambor.model)
lambor.drive()
lambor.signature()

wave = motor("wave",10,"Bet bet")
print(wave.name,wave.size,wave.model)
wave.drive()
wave.signature()