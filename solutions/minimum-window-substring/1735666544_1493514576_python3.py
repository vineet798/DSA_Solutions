class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res = ""
        window_len,l,r = max(len(s),len(t)),0,0
        counter = Counter(t)
        s_words = {}
        move_right = False
        move_left = False
        #print(counter)
        prev = -1
        for r in range(len(s)):
            #print(l,r, s_words)
            move_right = False
            if s[r] in counter and s[r] in s_words:
                s_words[s[r]] += 1
            if s[r] in counter and s[r] not in s_words:
                s_words[s[r]] = 1
            for each in counter:
                if each not in s_words or s_words[each] < counter[each]:
                    move_right = True
            if move_right == True:
                continue
            elif move_right == False:
                while l <= r:
                    if r-l < window_len:
                        #print('entered',l,r)
                        res = s[l:r+1]
                        window_len = r-l
                    #print('moving left',l,r)
                    move_left = True
                    if s[l] in s_words:
                        s_words[s[l]] -=1
                    for each in counter:
                        if each not in s_words or s_words[each] < counter[each]:
                            move_left = False
                    l = l + 1
                    if move_left == False:
                        break

                    




        return res
            




        #we could do this with an array of len 26 too

        