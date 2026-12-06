from typing import List

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        # 1. 初始化：一开始每个人的老大都是自己（节点编号 1 到 n）
        parent = list(range(n + 1))
        
        # 2. 查找老大（带路径压缩优化，查一次就把沿途小弟直接挂在老大名下）
        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        # 3. 逐条加边，边加边检查
        for u, v in edges:
            root_u = find(u)
            root_v = find(v)
            
            # 如果两人已经是同一个老大，说明原本就连通，再连这条边必成环！
            if root_u == root_v:
                return [u, v]
            
            # 否则合并两个帮派（让 u 的老大认 v 的老大做大哥）
            parent[root_u] = root_v
            
        return []
