class circle:
    def __init__(self,radius):
        self.radius = radius
    def calculate_area(self):
        return 3.14 * self.radius*self.radius
    def cal_perimeter(self):
        return 2*3.14*self.radius
obj=circle(5)
print("area of circle",obj.calculate_area())
print("perimeter of circle ", obj.cal_perimeter())