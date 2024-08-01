class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        i = 0
        j = 0
        check = strs[0]

        while 1 == 1:
            if j < len(check) and j < len(strs[i]):
                if strs[i][j] == check[j]:
                    print('check',check[j])
                    print('strs' ,strs[i][j])
                    print("i:",i)
                    i = i+1
                else:
                    break
                if i == len(strs):
                    j = j + 1
                    print("j",j)
                    i = 0
            else:
                break
        return strs[0][0:j]
           

        