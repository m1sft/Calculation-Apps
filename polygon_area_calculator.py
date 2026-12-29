class Rectangle:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, width):
        self.width = width

    def set_height(self, height):
        self.height = height

    def get_area(self):
        area = self.width * self.height
        return area

    def get_perimeter(self):
        perimeter = 2 * self.width + 2 * self.height
        return perimeter

    def get_diagonal(self):
        diagonal = (self.width ** 2 + self.height ** 2) ** .5
        return diagonal

    def get_picture(self):
        num_lines = self.height
        num_patterns = self.width

        if num_lines < 50 and num_patterns < 50:
            return ('*'*num_patterns + '\n') * self.height
        else:
            return "Too big for picture"

    def get_amount_inside(self, shape):
        num_fits = int(self.get_area() / shape.get_area())
        return num_fits

    def __str__(self):
        return f'Rectangle(width={self.width}, height={self.height})'


class Square(Rectangle):

    def __init__(self, side_length):
        self.width = side_length
        self.height = side_length

    def set_side(self, side_length):
        self.width = side_length
        self.height = side_length

    def __str__(self):
        return f'Square(side={self.width})'
