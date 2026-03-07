class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        column_map = defaultdict(set)
        row_map = defaultdict(set)
        grid_map = defaultdict(set)

        for i in range(len(board)):
            for j in range(len(board[i])):
                if board[i][j] == ".":
                    continue
                if board[i][j] in row_map[i]:
                    #print("1",i,j)
                    return False
                if board[i][j] in column_map[j]:
                    #print("2",i,j)
                    return False
                if board[i][j] in grid_map[(i//3,j//3)]:
                    #print("3",i,j)
                    return False
                row_map[i].add(board[i][j])
                column_map[j].add(board[i][j])
                grid_map[(i//3,j//3)].add(board[i][j])
        
        return True

            