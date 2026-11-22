from Tea import Tea


class SpecialtyTea(Tea):
    PRICES = {"S": 12.00, "M": 16.00, "L": 20.00}

    def __init__(self, size, name):
        super().__init__(size)
        self.name = name
        self.setPrice(SpecialtyTea.PRICES.get(size, 0.0))

    def getName(self):
        return self.name

    def getTeaDetails(self):
        details = "SPECIALTY TEA\n"
        details += "Size: {}\n".format(self.getSize())
        details += "Name: {}\n".format(self.name)
        details += "Price: ${:.2f}\n".format(self.getPrice())
        return details