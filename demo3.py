class calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b != 0:
            return self.a // self.b
        else:
            return "Cannot divide by zero"
    def average(self):
        return (self.a + self.b) / 2
d1 = calculator(4,3)

print(d1.add())
print(d1.subtract())
print(d1.multiply())
print(d1.divide())
print(d1.average())