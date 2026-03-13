class Product:
    def __init__(self, p):
        self.p = p
    @property
    def p(self):
        return self._p
    @p.setter
    def p(self, v):
        if v > 0:
            self._p = v
        else:
            raise ValueError("Invalid")
    def __str__(self):
        return str(self._p)
p1 = Product(150000)
print(p1)