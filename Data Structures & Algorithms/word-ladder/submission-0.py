from collections import defaultdict, deque
from typing import List

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordset = set(wordList)
        if endWord not in wordset:
            return 0
        
        # 1. 收集所有节点（确保起点也在里面）
        all_words = list(wordset)
        if beginWord not in wordset:
            all_words.append(beginWord)
            
        # 2. 第一步：两两比较，完整建图
        graph = defaultdict(list)
        n = len(all_words)
        for i in range(n):
            for j in range(i + 1, n):
                w1, w2 = all_words[i], all_words[j]
                # 计算两个单词有几个字母不同
                diff = 0
                for x, y in zip(w1, w2):
                    if x != y:
                        diff += 1
                    if diff > 1:
                        break
                # 恰好差1个字母，建立双向边
                if diff == 1:
                    graph[w1].append(w2)
                    graph[w2].append(w1)
                    
        # 3. 第二步：BFS 寻找 beginWord 到 endWord 的最近距离
        queue = deque([(beginWord, 1)]) # (当前单词, 经过的单词总数)
        visited = set([beginWord])
        
        while queue:
            curr, dist = queue.popleft()
            
            # 第一次遇到终点，直接返回最短距离
            if curr == endWord:
                return dist
            
            # 遍历当前单词的所有邻居
            for nxt in graph[curr]:
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append((nxt, dist + 1))
                    
        return 0

        
        


        


