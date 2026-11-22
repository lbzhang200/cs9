class TeaOrder:
    def __init__(self, distance):
        self.teas = []
        self.distance = distance

    def getDistance(self):
        return self.distance

    def addTea(self, tea):
        self.teas.append(tea)

    def getTotalPrice(self):
        total = 0.0
        for tea in self.teas:
            total += tea.getPrice()
        return total

    def getOrderDescription(self):
        desc = "******\n"
        desc += "Shipping Distance: {} miles\n".format(self.distance)
        for tea in self.teas:
            desc += tea.getTeaDetails()
            desc += "\n----\n"
        desc += "TOTAL ORDER PRICE: ${:.2f}\n".format(self.getTotalPrice())
        desc += "******\n"
        return desc