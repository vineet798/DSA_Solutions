class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        window = len(s1)
        counter = Counter(s1)
        words = {}

        l = 0
        for r in range(len(s2)):
            if s2[r] not in words:
                words[s2[r]] = 1
            else:
                words[s2[r]] +=1
            
            if r - l > window-1:
                l = r - window
                words[s2[l]] -= 1
                if words[s2[l]] ==0:
                    words.pop(s2[l])
                    #print("this is working :)")

            #print(words, counter)

            if words == counter:
                return True

        return False           

        

        