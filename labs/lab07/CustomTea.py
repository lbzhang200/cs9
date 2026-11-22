from Tea import Tea


class CustomTea(Tea):
    BASE_PRICES = {"S": 10.00, "M": 15.00, "L": 20.00}
    FLAVOR_PRICES = {"S": 0.25, "M": 0.50, "L": 0.75}

    def __init__(self, size, base):
        super().__init__(size)
        self.base = base
        self.flavors = []
        self.setPrice(CustomTea.BASE_PRICES.get(size, 0.0))

    def setBase(self, base):
        self.base = base

    def getBase(self):
        return self.base

    def addFlavor(self, flavor):
        self.flavors.append(flavor)
        self.setPrice(self.getPrice() + CustomTea.FLAVOR_PRICES.get(self.getSize(), 0.0))

    def getTeaDetails(self):
        details = "CUSTOM TEA\n"
        details += "Size: {}\n".format(self.getSize())
        details += "Base: {}\n".format(self.base)
        details += "Flavors:\n"
        for flavor in self.flavors:
            details += "\t+ {}\n".format(flavor)
        details += "Price: ${:.2f}\n".format(self.getPrice())
        return details

    def getTeaDetails(self):
        details += "CUSTOM TEA\n"
        details += "Size: {}\n".format(self.getSize())
        details += "Base: {}\n".format(self.base)
        details += "Flavors:\n"

        for flavor in self.flavors:
            details += "\t+ {}\n".format(flavor)

        details += "Price: ${:.2f}\n".format(self.getPrice())
        return details 

    def addFlavor(self, flavor):
        self.flavors.append(flavor)
        self.setPrice(self.getPrice() + CustomTea.FLAVOR_PRICES.get(self.getSize(), 0.0))

    def addFlavor(self, flavor):
        self.flavors.append(flavor)
        self.setPrice(self.getPrice() + CustomTea.FLAVOR_PRICES.get(self.getSize(), 0.0))


    def getTeaDetails(self):
        details += "CUSTOM TEA \n"
        details += "Size {}\n".format(self.getSize())
        details += "Base: {}\n/".format(self.base)
        details += "Flavors:\n"

        for flavor in self.flavors:
            details += "Price: ${:.2f}\n".format(self.getPrice())

    def addFlavor(self, flavor):
        self.flavors.append(flavor)
        self.setPrice(self.getPrice() + CustomTea.FLAVOR_PRICES.get(self.getSize(), 0.0))