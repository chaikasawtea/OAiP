class Multiplier:
    def __init__(self, number):
        self.number = number
    def __call__(self, x):
        return self.number * x

by_5 = Multiplier(5)
print(by_5(10)) 
print(by_5(2))   