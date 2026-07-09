import copy
import random
# Consider using the modules imported above.


class Hat:

    def __init__(self, **kwargs):
        self.contents = list()
        for key, value in kwargs.items():
            for i in range(value):
                self.contents.append(key)

    def draw(self, num_draw):
        draw_list = list()

        if len(self.contents) > num_draw:
            for i in range(num_draw):
                item = self.contents.pop(int(random.random() * len(self.contents)))
                draw_list.append(item)
            return draw_list
        else:
            return self.contents


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    display = ''
    for i in range(num_experiments):
        expected_copy = copy.deepcopy(expected_balls)
        hat_copy = copy.deepcopy(hat)
        drawn_colours = hat_copy.draw(num_balls_drawn)

        for j in drawn_colours:
            if j in expected_copy:
                expected_copy[j] -= 1

        count = 0
        for k in expected_copy.values():
            if all(k <= 0):
                count += 1

        display = count / num_experiments

    return display
