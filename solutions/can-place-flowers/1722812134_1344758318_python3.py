class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        count = 0
        i = 1
        if flowerbed == [0]:
            count = 1
            if count > n or count == n:
                return True
            else:
                return False
        if len(flowerbed) > 1 and flowerbed[0] == 0 and flowerbed[1] == 0:
            count += 1
            flowerbed[0] = 1
        if len(flowerbed) > 2 and flowerbed[len(flowerbed)-1] == 0 and flowerbed[len(flowerbed)-2] == 0:
            count +=1
            flowerbed[len(flowerbed)-1] = 1
        while i < len(flowerbed)-1:
            if flowerbed[i] == 0 and flowerbed[i+1] == 0 and flowerbed[i-1] == 0:
                count += 1
                i = i + 2
            else:
                i = i + 1
            
            print(count)
           
        
        if count > n or count == n:
            return True
        else:
            return False
        