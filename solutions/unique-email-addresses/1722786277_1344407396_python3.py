class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        dict = {}
        s = ''
        count = 0
        for i in range(len(emails)):
            s = ''
            for j in range(len(emails[i])):
                if "+" in emails[i] and j > emails[i].index("+") and j < emails[i].index("@"):
                    continue
                if emails[i][j] != '.' and emails[i][j] != "+":
                    s += emails[i][j]
                if emails[i][j] == '@':
                    s += emails[i][j+1::]
                    break
            if s not in dict and s!='':
                dict[s] = 1
        return len(dict.keys())
                

        