class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        queue = deque()
        queue.append(s)
        cache = set()
        while queue:

            cur = queue.popleft()
            if cur == "":
                return True

            for word in wordDict:
                if cur[:len(word)] == word:
                    if cur[len(word):] in cache:
                        continue
                    queue.append(cur[len(word):])
                    cache.add(cur[len(word):])
        

        return False
            

