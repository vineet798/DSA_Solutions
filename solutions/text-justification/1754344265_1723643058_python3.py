class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:

        res = []
        line, length = [], 0
        i = 0
        while i < len(words):


            if length + len(words[i])+len(line) > maxWidth:
                extra_space = maxWidth - length

                spaces = extra_space // max(1,len(line)-1)
                e_space = extra_space % max(1,len(line)-1)

                for j in range(max(1,len(line)-1)):
                    line[j] += ' '*spaces
                
                    if e_space:
                        line[j] += ' '
                        e_space -=1
                
                res.append("".join(line))

                line = []
                length = 0

            line.append(words[i])
            length += len(words[i])
            i +=1
        
        last_line = ' '.join(line)
        t = maxWidth - len(last_line)
        res.append(last_line + ' '*t)

        return res


        