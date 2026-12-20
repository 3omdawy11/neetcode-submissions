class Node:
    def __init__(self, number):
        self.number = number
        self.next = []

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        from collections import defaultdict
        graph = defaultdict(set)
        # Build Graph
        for pre in prerequisites:
            source = pre[1]
            des = pre[0]
            graph[source].add(des)

        
        visited = set()
        done = set()

        def dfs(course):
            if course in visited:
                return True
            if course in done:
                return False
            
            visited.add(course)

            for nxt in graph[course]:
                if dfs(nxt):
                    return True
            
            visited.remove(course)
            done.add(course)

            return False
        
        for course in range(numCourses):
            if dfs(course):
                return False

        return True



        # Look for Cycle
            

        return True