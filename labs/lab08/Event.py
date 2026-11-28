class Event:
    def __init__(self, day, time, location):
        self.day = day
        self.time = time
        self.location = location.upper()

    def __eq__(self, rhs):
        if not isinstance(rhs, Event):
            return False 

        return self.day == rhs.day and self.time == rhs.time and self.location == rhs.location

    def __str__(self):
        t = self.time
        timeStr = f"{t[0]//100:0>2}:{t[0]%100:0>2} - {t[1]//100:0>2}:{t[1]%100:0>2}"
        return f"{self.day} {timeStr}, {self.location}"