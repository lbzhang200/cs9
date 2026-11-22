class QueueEmptyException(Exception):
    pass


class OrderQueue:
    def __init__(self):
        self.heapList = [0]
        self.currentSize = 0

    def isEmpty(self):
        return self.currentSize == 0

    def size(self):
        return self.currentSize

    def percUp(self, i):
        while i // 2 > 0:
            if self.heapList[i].getDistance() > self.heapList[i // 2].getDistance():
                self.heapList[i], self.heapList[i // 2] = self.heapList[i // 2], self.heapList[i]
            i = i // 2

    def addOrder(self, teaOrder):
        self.heapList.append(teaOrder)
        self.currentSize += 1
        self.percUp(self.currentSize)

    def maxChild(self, i):
        if i * 2 + 1 > self.currentSize:
            return i * 2
        if self.heapList[i * 2].getDistance() > self.heapList[i * 2 + 1].getDistance():
            return i * 2
        return i * 2 + 1

    def percDown(self, i):
        while i * 2 <= self.currentSize:
            mc = self.maxChild(i)
            if self.heapList[i].getDistance() < self.heapList[mc].getDistance():
                self.heapList[i], self.heapList[mc] = self.heapList[mc], self.heapList[i]
            i = mc

    def processNextOrder(self):
        if self.currentSize == 0:
            raise QueueEmptyException()
        root = self.heapList[1]
        self.heapList[1] = self.heapList[self.currentSize]
        self.heapList.pop()
        self.currentSize -= 1
        self.percDown(1)
        return root.getOrderDescription()