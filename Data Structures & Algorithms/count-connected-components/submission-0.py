class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        graph = {i: [] for i in range(n)}

        for sou, des in edges:
            graph[sou].append(des)
            graph[des].append(sou)

        visited = set()

        def dfs(number):
            if number in visited:
                return

            visited.add(number)
            for node in graph[number]:
                dfs(node)

            return

        counter = 0

        for i in range(n):
            if not (i in visited):
                counter += 1
                dfs(i)

        return counter