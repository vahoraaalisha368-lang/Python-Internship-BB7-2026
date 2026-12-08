class EvenNumbers:

    def __init__(self, n):
        self.n = n
        self.count = 0
        self.number = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.count < self.n:
            value = self.number
            self.number += 2
            self.count += 1
            return value
        else:
            raise StopIteration


print("Even Numbers:")

for num in EvenNumbers(4):
    print(num)