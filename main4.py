class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, l, w):
        self.l = l
        self.w = w
    def area(self):
        return self.l * self.w

class Square(Rectangle):
    def __init__(self, s):
        super().__init__(s, s)

r = Rectangle(5, 3)
s = Square(4)

print(r.area())
print(s.area())