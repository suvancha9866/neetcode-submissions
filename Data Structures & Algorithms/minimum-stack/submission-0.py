class MinStack:

    def __init__(self):
        self.listy = []
        

    def push(self, val: int) -> None:
        return self.listy.append(val)
        

    def pop(self) -> None:
        return self.listy.pop()
        

    def top(self) -> int:
        return self.listy[len(self.listy) - 1]
        

    def getMin(self) -> int:
        test = sorted(self.listy)
        return test[0]
        
