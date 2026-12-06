from collections import Counter,defaultdict,deque


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        res = []
        for course,pre in prerequisites:
            graph[pre].append(course)

        indegree = Counter(course for course,_ in prerequisites)

        queue = deque([i for i in range(numCourses) if indegree[i]==0])
        learned_count = 0
        while queue:
            curr = queue.popleft()  # 拿出一门当前可以学的课
            learned_count += 1      # 成功修完一门！
            res.append(curr)

            # 遍历这门课能解锁的所有后续课程
            for next_course in graph[curr]:
                indegree[next_course] -= 1  # 后续课程的前置要求减 1
                # 如果前置要求全部清零，说明这门课也可以学了，加入队列！
                res.append(next_course)
                if indegree[next_course] == 0:
                    queue.append(next_course)

        if learned_count == numCourses:
            return res

        else:
            return []


        