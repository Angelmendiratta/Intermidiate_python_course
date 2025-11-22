class square:
    slides = 4
    def __init__(self):
        self.height = 0


    def area(self):
        return self.height*self.height

my_shape = square()
my_shape.height = 20
print(my_shape.area())
print(my_shape.slides)