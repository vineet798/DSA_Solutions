class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        charCount = {}
        charCount2 = {}
        length = 0
        count = 0

        for i in range(len(chars)):
            charCount.setdefault(chars[i],0)
            charCount[chars[i]] += 1
        
        for i in range(len(words)):
            charCount2 = {}
            for j in range(len(words[i])):
                charCount2.setdefault(words[i][j],0)
                charCount2[words[i][j]] += 1
                length = j+1
                if words[i][j] not in charCount:
                    length = 0
                    break
                elif charCount2[words[i][j]] > charCount[words[i][j]]:
                    length = 0
                    break
            
            count += length
        return count




        