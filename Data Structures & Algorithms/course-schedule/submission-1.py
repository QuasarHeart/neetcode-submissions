from collections import Counter, defaultdict, deque
from typing import List

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # 第 1 步：建图（邻接表）和统计入度
        # graph 记录“学完某门课后，能解锁哪些后续课程”
        graph = defaultdict(list)
        for course, pre in prerequisites:
            graph[pre].append(course)
            
        # 用 Counter 统计每门课有几个前置要求（入度）
        indegree = Counter(course for course, pre in prerequisites)
        
        # 第 2 步：把所有入度为 0（无前置要求）的课程放入队列
        # 注意：如果某门课不在 indegree 里，Counter 会默认返回 0
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        
        # 记录已经成功修完的课程数量
        learned_count = 0
        
        # 第 3 步：开始“剥洋葱”（BFS 循环）
        while queue:
            curr = queue.popleft()  # 拿出一门当前可以学的课
            learned_count += 1      # 成功修完一门！
            
            # 遍历这门课能解锁的所有后续课程
            for next_course in graph[curr]:
                indegree[next_course] -= 1  # 后续课程的前置要求减 1
                # 如果前置要求全部清零，说明这门课也可以学了，加入队列！
                if indegree[next_course] == 0:
                    queue.append(next_course)
                    
        # 第 4 步：判断修完的课程数是否等于总课程数
        return learned_count == numCourses
