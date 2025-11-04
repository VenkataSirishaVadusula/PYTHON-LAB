# OOP: 10.1 - 10.3
class Product:
    def __init__(self, name, amount, price):
        self.name = name; self.amount = amount; self.price = price
    def get_price(self, qty):
        if qty < 10: disc = 0
        elif qty < 100: disc = 0.10
        else: disc = 0.20
        return qty * self.price * (1 - disc)
    def make_purchase(self, qty):
        if qty > self.amount:
            raise ValueError("Not enough stock")
        self.amount -= qty

class Time:
    def __init__(self, seconds):
        self.seconds = int(seconds)
    def convert_to_minutes(self):
        m = self.seconds // 60
        s = self.seconds % 60
        return f"{m}:{s:02d}"
    def convert_to_hours(self):
        h = self.seconds // 3600
        m = (self.seconds % 3600) // 60
        s = self.seconds % 60
        return f"{h}:{m:02d}:{s:02d}"

class Converter:
    factors_to_meters = {
        "inches": 0.0254, "feet": 0.3048, "yards": 0.9144, "miles": 1609.344,
        "kilometers": 1000.0, "meters":1.0, "centimeters":0.01, "millimeters":0.001
    }
    def __init__(self, length, unit):
        self.meters = length * self.factors_to_meters[unit]
    def to(self, unit):
        return self.meters / self.factors_to_meters[unit]
    # convenience methods
    def inches(self): return self.to("inches")
    def feet(self): return self.to("feet")
    def yards(self): return self.to("yards")
    def miles(self): return self.to("miles")
    def kilometers(self): return self.to("kilometers")
    def meters_(self): return self.to("meters")
    def centimeters(self): return self.to("centimeters")
    def millimeters(self): return self.to("millimeters")

if __name__ == "__main__":
    p = Product("Widget", 50, 2.5)
    print("Price for 20:", p.get_price(20))
    t = Time(230)
    print("Minutes:", t.convert_to_minutes(), "Hours:", t.convert_to_hours())
    c = Converter(9, "inches")
    print("Feet:", c.feet())
