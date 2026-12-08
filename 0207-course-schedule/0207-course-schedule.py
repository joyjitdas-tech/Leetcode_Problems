
from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

      
        for course, pre in prerequisites:
            adj[pre].append(course)
            indegree[course] += 1

        queue = deque()

      
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        count = 0

        while queue:
            node = queue.popleft()
            count += 1

            for neighbour in adj[node]:
                indegree[neighbour] -= 1

                if indegree[neighbour] == 0:
                    queue.append(neighbour)

        return count == numCourses
