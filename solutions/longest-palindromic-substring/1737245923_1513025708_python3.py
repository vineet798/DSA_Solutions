class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_len = float("-inf")  # Track longest even-length palindrome
        max_len1 = float("-inf")  # Track longest odd-length palindrome
        word = ""  # Even-length palindrome
        word1 = ""  # Odd-length palindrome

        # Handle edge cases
        if len(s) == 0:
            return None
        if len(s) < 2:
            return s

        for i in range(len(s) - 1):
            # Check for even-length palindromes
            if s[i] == s[i + 1]:
                l, r = i, i + 1
                while l > -1 and r < len(s) and s[l] == s[r]:
                    if r - l > max_len:
                        max_len = r - l
                        word = s[l:r + 1]
                    elif r - l == max_len:
                        if s[l:r + 1] < word:
                            word = s[l:r + 1]
                    l -= 1
                    r += 1

            # Check for odd-length palindromes
            l1, r1 = i - 1, i + 1
            while l1 > -1 and r1 < len(s) and s[l1] == s[r1]:
                if r1 - l1 > max_len1:
                    max_len1 = r1 - l1
                    word1 = s[l1:r1 + 1]
                elif r1 - l1 == max_len1:
                    if s[l1:r1 + 1] < word1:
                        word1 = s[l1:r1 + 1]
                l1 -= 1
                r1 += 1

        # Compare the longest palindromes (even and odd) and return the longer one
        if len(word1) > len(word):
            return word1
        elif len(word) > len(word1):
            return word
        else:
            return word if word != "" else s[0]
