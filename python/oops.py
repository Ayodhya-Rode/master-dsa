
class Animal:
    def __init__(self, name, age):      #instance method
        self.name = name
        self.age = age
        print(self)

    def detail (self, color) :      #instance method
        self.color = color
        print(f"color is {self.color}")

    @classmethod
    def clg(cls):
        print(f"hello")
        print(cls)

cat = Animal("cat", 3)
# dog = Animal("dog",5)

# cat.detail("white")
# dog.detail("black")
Animal.clg()
