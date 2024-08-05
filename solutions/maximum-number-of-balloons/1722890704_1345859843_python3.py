class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        dict = {
            'b': 0,
            'a': 0,
            'l': 0,
            'o': 0,
            'n': 0,
        }
        for i in range(len(text)):
            if text[i] in dict:
                if text[i] == 'l' or text[i] == 'o':
                    dict[text[i]] += .5
                else:
                    dict[text[i]] += 1
        return int(min((dict.values())))

        