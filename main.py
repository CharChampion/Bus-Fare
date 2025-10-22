class Vehicle:
    def __init__(self, capacity, n):
        self.capacity = capacity
        self.n = n
    def Fare(self):
        print(f"fare total = {self.total}")

class Bus(Vehicle):
    def __init__(self, capacity, n, total):
        self.total = total
        total == n*(capacity + 10)
        Vehicle.__init__(self, capacity, n)

obj1 = Bus(100,50, 5500)
obj1.Fare()
