class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        m = dict()

        for c, p in prerequisites:
            if c not in m:
                m[c] = [p]
            else:
                m[c].append(p)
        

        visited = set()
        def dfs(course):
            if course in visited:
                return False
            if course not in m or m[course] == []:
                return True
            
            visited.add(course)
            for pre in m[course]:
                if not dfs(pre):
                    return False
            visited.remove(course)
            m[course] = []
            return True

        for c,r in prerequisites:
            if not dfs(c):
                return False
               
        #print(m)
        
        return True
        