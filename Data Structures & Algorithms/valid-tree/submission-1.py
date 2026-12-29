class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if (n-1) != len(edges):
            return False
        graph = {i: [] for i in range(n)}
        for sou, des in edges:
            graph[sou].append(des)
            graph[des].append(sou)
        visited = set()
        done = set()
        def dfs(number):
            if number in visited:
                return
            visited.add(number)
            for node in graph[number]:
                dfs(node)

            done.add(number)
            visited.remove(number)
            graph[number] = []
            return

        dfs(0)
        return (len(done) == n)