class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagram_dict = {}

        for word in strs:
            word_sorted = "".join(sorted(word))
            if word_sorted in anagram_dict:
                anagram_dict[word_sorted].append(word)
            else:
                anagram_dict[word_sorted] = [word]
    
        res = []
        for anagram in anagram_dict:
            res.append(anagram_dict[anagram])

        return res
        