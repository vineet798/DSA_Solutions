class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        m = dict()

        for c, p in prerequisites:
            if c not in m:
                m[c] = [p]
            else:
                m[c].append(p)
            
        for c, p in prerequisites:
            if p in m:

                queue = deque()
                queue.append(p)
                visited = set()
                while queue:
                    node = queue.popleft()
                    for each in m[node]:
                        if each == c:
                            return False
                        if each in visited:
                            continue
                        if each in m:
                            queue.append(each)

                        visited.add(each) 

               
        #print(m)
        
        return True
        