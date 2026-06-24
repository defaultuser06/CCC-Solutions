class Infinity(int):
    def __le__(self, x: int) -> bool:
        return True
    def __gt__(self,x:int) -> bool:
        return False
    def __repr__(self):
        return "Infinity"
    def __str__(self):
        return "Infinity"
    def __sub__(self, x: int) -> int:
        return self
    def __add__(self, x: int) -> int:
        return self
    def __mul__(self, x: int) -> int:
        return self
    def __truediv__(self, x: int) -> float:
        return self
    def __bool__(self) -> bool:
        return True
    def __and__(self, n: int) -> int:
        return True
    def __ceil__(self) -> int:
        return self
    def __eq__(self, x: object) -> bool:
        return isinstance(x,self)
if __name__=="__main__":
    x=Infinity()
    print(x>10000000000000000000000000000000000)
    print(x<2**1000)