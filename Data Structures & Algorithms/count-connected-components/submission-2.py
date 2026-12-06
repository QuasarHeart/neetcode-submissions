from collections import Counter,defaultdict,deque

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph = defaultdict(list)
        visited = set()
        for i,j in edges:
            graph[i].append(j)
            graph[j].append(i)
        
        queue = deque()
        count = 0
        for node in range(n):
            if node not in visited:
                count+=1
                queue.append(node)  
                visited.add(node)
                while queue:
                    curr = queue.popleft()
                    for next_node in graph[curr]:
                        if next_node not in visited:
                            queue.append(next_node)
                            visited.add(next_node)

        return count
                


        

            


        