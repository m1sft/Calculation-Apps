import re


def arithmetic_arranger(problems, solve=False):
    top = ""
    bottom = ""
    result = ""
    lines = ""

    for i in problems:

        if len(problems) > 5:
            return "Error: Too many problems"

        if re.search("[^\s0-9.+-]", i):
            if re.search("[/]", i) or re.search("[*]", i):
                return "Error: Operator must be '+' or '-'."
            return "Error: Numbers must only contain digits"

        current_sum = ""
        first_num = i.split(" ")[0]
        operator = i.split(" ")[1]
        second_num = i.split(" ")[2]

        if len(first_num) >= 5 or len(second_num) >= 5:
            return "Error: Numbers cannot be more than four digits."
        if operator == "+":
            current_sum = str(int(first_num) + int(second_num))
        else:
            current_sum = str(int(first_num) - int(second_num))

        padding = max(len(first_num), len(second_num)) + 2
        first = str(first_num).rjust(padding)
        second = operator + str(second_num).rjust(padding - 1)
        dash = ""
        res = str(current_sum).rjust(padding)
        for j in range(padding):
            dash += "-"

        if i != problems[-1]:
            top += first + '    '
            bottom += second + '    '
            lines += dash + '    '
            result += res + '    '
        else:
            top += first
            bottom += second
            lines += dash
            result += res

    if solve:
        arranged_problems = f"{top.rstrip()}\n{bottom.rstrip()}\n{lines.rstrip()}\n{result.rstrip()}"
    else:
        arranged_problems = f"{top.rstrip()}\n{bottom.rstrip()}\n{lines.rstrip()}"

    return arranged_problems


print(arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49"], True))
