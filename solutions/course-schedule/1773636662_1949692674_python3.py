class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        adj = defaultdict(list)

        for o, d in prerequisites:
            adj[o].append(d)

        visited = set()
        visiting = set()
        def dfs(course: int) -> bool:
            
            if course in visited:
                return True
            if course in visiting:
                return False
            
            visiting.add(course)

            for c in adj[course]:
                if (dfs(c) == False):
                    return False

            visiting.remove(course)
            visited.add(course)
            return True
        
        for cs in range(numCourses):
            for c in adj[cs]: 
                if (dfs(c) == False):
                    return False
            
        return True
        
