class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        count = 0
        i = 0
        arr = []
        flag = True
        count1 = Counter(p)
        while i+len(p)-1 < len(s):
            flag = True
            count = Counter(s[i:i+len(p)])
            #print(count)
            #print('Count1:',count1)
            for val in count1:
                #print("val",val)
                #print(count1[val], count[val])
                if count1[val] != count[val]:
                    #print(count1[val], count[val])
                    flag = False
            if flag == True:
                arr.append(i)
            i = i + 1
        
        return arr
            




        