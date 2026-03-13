class Hoa:
    def __init__(self, t, m):
        self.t = t
        self.m = m

    def __str__(self):
        return f"{self.t} - {self.m}"

h = Hoa("Hồng", "Vàng")
print(h)