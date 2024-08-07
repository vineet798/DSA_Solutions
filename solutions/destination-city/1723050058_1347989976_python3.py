class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        path = {}

        for i in range(len(paths)):
            path[paths[i][0]] = paths[i][1]
        
        for i in path:
            if path[i] not in path.keys():
                return path[i]

        