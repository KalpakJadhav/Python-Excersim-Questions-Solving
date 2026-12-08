
class Clock:
    def __init__(self, hour, minute):
        total_minutes = hour * 60 + minute
        self.minutes = total_minutes % (24 * 60)

    def __repr__(self):
        return f"Clock({self.minutes // 60}, {self.minutes % 60})"

    def __str__(self):
        hour = self.minutes // 60
        minute = self.minutes % 60
        return f"{hour:02d}:{minute:02d}"

    def __eq__(self, other):
        if not isinstance(other, Clock):
            return NotImplemented

        return self.minutes == other.minutes

    def __add__(self, minutes):
        return Clock(0, self.minutes + minutes)

    def __sub__(self, minutes):
        return Clock(0, self.minutes - minutes)
