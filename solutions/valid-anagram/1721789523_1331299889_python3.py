class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict = {}
        for letter in s:
            dict[letter] = dict.setdefault(letter, 0) + 1
            

        for letter in t:
            if letter in dict:
                dict[letter] -=1
            else:
                return False
       

        for each in dict.keys():
            if dict[each] != 0:
                return False
        
        return True

        
        