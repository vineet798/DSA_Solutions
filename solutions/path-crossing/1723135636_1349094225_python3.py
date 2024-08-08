class Solution:
    def isPathCrossing(self, path: str) -> bool:
        loc = set()
        usum = 0
        lsum = 0
        loc.add((usum,lsum))
        for i in range(len(path)):
            if path[i] == "N":
                usum += 1
            if path[i] == "S":
                usum -=1
            if path[i] == "E":
                lsum +=1
            if path[i] == "W":
                lsum -=1
            if (usum,lsum) not in loc:
                loc.add((usum,lsum))
            else:
                return True
        return False
            


        