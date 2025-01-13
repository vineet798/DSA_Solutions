class TimeMap:

    def __init__(self):
        self.values  = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.values:
            self.values[key] = [(value,timestamp)]
            #print(self.values)
        else:
            self.values[key].append((value, timestamp))
            #print(self.values)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.values or timestamp < self.values[key][0][-1]:
            return ""
        else:
            l = 0
            r = len(self.values[key])-1
            closest = -1
        while l <= r:
            m = (l+r)//2
            if timestamp >= self.values[key][m][-1]:
                if self.values[key][m][-1] > closest:
                    closest = m
                    #print(closest,timestamp)
                l = m + 1
            else:
                r = m - 1
        return self.values[key][closest][0]
                
                

        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)