class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return
        
        rows, cols = len(board), len(board[0])
        
        def dfs(r: int, c: int) -> None:
            # 越界或当前格子不是 'O' 时直接返回
            if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != 'O':
                return
            
            # 将与边界相连的 'O' 临时标记为 '#'，同时起到“已访问”的作用，防止死循环
            board[r][c] = '#'
            
            dfs(r - 1, c)
            dfs(r + 1, c)
            dfs(r, c - 1)
            dfs(r, c + 1)
        
        # 1. 从第一行和最后一行的所有 'O' 出发进行 DFS
        for c in range(cols):
            dfs(0, c)
            dfs(rows - 1, c)
            
        # 2. 从第一列和最后一列的所有 'O' 出发进行 DFS
        for r in range(rows):
            dfs(r, 0)
            dfs(r, cols - 1)
            
        # 3. 统一翻转：被围绕的 'O' 变 'X'，安全的 '#' 恢复为 'O'
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == '#':
                    board[r][c] = 'O'
