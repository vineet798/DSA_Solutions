class MinStack:

    def __init__(self):
        self.values = []
        self.backup = []

    def push(self, val: int) -> None:
        self.values.append(val)
        #print(self.values)

        if not self.backup:
            self.backup.append(val)
            return 

        if val <= self.backup[-1]:
            self.backup.append(val)
        #print('adding to backups', val, self.min)
        #print('actual',self.values)
        #print('backup', self.backup)
           

    def pop(self) -> None:
        if self.values and self.values[-1] == self.backup[-1]:
            self.backup.pop()

        self.values.pop()
        #print('actual',self.values)
        #print('backup', self.backup)

    def top(self) -> int:
        if self.values:
            return self.values[-1]
        

    def getMin(self) -> int:
        if self.backup:
            return self.backup[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()