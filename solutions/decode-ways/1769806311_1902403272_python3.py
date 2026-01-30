class Solution:
    def numDecodings(self, s: str) -> int:
        def decodedfs(i, memo):
            if i == len(s):
                return 1
            if i > len(s):
                return 0
            if s[i] == '0':
                return 0

            if i in memo:
                return memo[i]

            ways = decodedfs(i+1, memo)

            if i+1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                ways += decodedfs(i+2, memo)

            memo[i] = ways
            return ways

        return decodedfs(0, {})
