from unicodedata import category


class Category:

    def __init__(self, category_name):
        self.category_name = category_name
        self.ledger = list()

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True

        return False

    def get_balance(self):
        balance = 0
        for i in self.ledger:
            balance += i["amount"]

        return balance

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, "Transfer to " + category.category_name)
            category.deposit(amount, "Transfer from " + self.category_name)
            return True

        return False

    def check_funds(self, amount):
        if self.get_balance() >= amount:
            return True

        return False

    def __str__(self):
        title = f'{self.category_name:*^30}\n'
        items = ""
        total = 0
        for i in self.ledger:
            items += f'{items["description"][0:23]:23}' + f'{items["amount"]:>7.2f}' + '\n'
            total += items["amount"]

        display = title + items + "Total: " + str(total)
        return display


# 'create_spend_chart' Method redited to Matheus Leopoldo @mtlpks on replit.com
def create_spend_chart(listofobjects):
    percentage = list()
    withdrawals = list()
    names = list()
    deposits = list()
    spent = 0
    # To create the chart, first we iterate through the list of objects
    for obj in listofobjects:
        # We create a list for object name, and two lists for deposits and withdrawals
        names.append(obj.name)
        for ind in range(0, len(obj.ledger)):
            info = list(obj.ledger[ind].items())
            amount = info[0][1]
            if amount < 0:
                withdrawals.append(abs(amount))
                spent += amount
    for op in withdrawals:
        percentage.append(abs((op / spent) * 100))
    print(percentage)
    chart = ['Percentage spent by category\n']
    i = 100
    while i >= 0:
        line = [f'{str(i).rjust(3)}| ']
        for k in percentage:
            if k >= i:
                line.append('o  ')
            else:
                line.append('   ')
        line.append('\n')
        chart.append(''.join(line))
        i -= 10
    chart.append('    ')
    for x in range(0, len(listofobjects)):
        chart.append('---')
    chart.append('-\n')
    biggest = None
    for name in names:
        if biggest is None or len(biggest) < len(name):
            biggest = name
    for letter in range(0, len(biggest)):
        line = ['     ']
        for name in names:
            try:
                line.append(name[letter] + '  ')
            except IndexError:
                line.append('   ')
        if letter != len(biggest) - 1:
            line.append('\n')
        joinedline = ''.join(line)
        chart.append(joinedline)
    joined_chart = ''.join(chart)
    return joined_chart
