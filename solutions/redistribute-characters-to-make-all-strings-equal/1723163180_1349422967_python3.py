class Solution:
    def makeEqual(self, words: List[str]) -> bool:
        #lets make a count for each letter found in the array
        #if that number is divisible by the number of strings in the array, each 

        count =  {}
        for i in range(len(words)):
            for j in range(len(words[i])):
                count.setdefault(words[i][j],0)
                count[words[i][j]] +=1

        for i in count:
            if count[i] % len(words) != 0:
                return False
        
        return True
        