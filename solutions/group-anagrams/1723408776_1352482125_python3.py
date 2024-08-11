class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = {}
        res = []
        for word in strs:
            if frozenset(Counter(word).items()) not in words:
                words[frozenset(Counter(word).items())] = [word]
            else:
                words[frozenset(Counter(word).items())].append(word)
        for lis in words:
            res.append(words[lis])
        
        return res



        