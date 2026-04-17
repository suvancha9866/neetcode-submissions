class MinStack:

    def __init__(self):
        self.tax = []
        

    def push(self, val: int) -> None:
        self.tax.append(val)
        

    def pop(self) -> None:
        self.tax.pop()

    def top(self) -> int:
        return self.tax[-1]
        

    def getMin(self) -> int:
        return min(self.tax)
        
