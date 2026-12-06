from collections import defaultdict, deque
from typing import List

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # 条件 1：树有 n 个节点，必须恰好有 n - 1 条边
        if len(edges) != n - 1:
            return False
        
        # 第 1 步：建无向图（双向添加）
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
            
        # 第 2 步：从节点 0 开始做常规 BFS，检查连通性
        queue = deque([0])
        visited = {0}  # 记录访问过的节点，防止无向图来回死循环
        
        while queue:
            curr = queue.popleft()
            for next_node in graph[curr]:
                if next_node not in visited:
                    visited.add(next_node)
                    queue.append(next_node)
                    
        # 条件 2：是否所有 n 个节点都被访问到了（全连通）
        return len(visited) == n


        
