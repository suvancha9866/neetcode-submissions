class TimeMap:

    def __init__(self):
        self.dictykeys = []
        self.dictyvals = []
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        #self.dicty[key] = (value, timestamp)
        if key not in self.dictykeys:
            self.dictykeys.append(key)
            self.dictyvals.append([(timestamp, value)])
        else:
            index = self.dictykeys.index(key)
            self.dictyvals[index].append((timestamp, value))
            
    def get(self, key: str, timestamp: int) -> str:
        if key not in self.dictykeys:
            return ""
        index = self.dictykeys.index(key)
        oneless = ""
        for i in range(len(self.dictyvals[index])):
            (x, y) = self.dictyvals[index][i]
            if timestamp == x:
                return y
            if x <= timestamp:
                oneless = y
        return oneless
        
        
