class Solution:
    def dfsRec(self, node: int):
        if node in self.visited:
            return 
        else:
            self.visited.add(node)
            for neigh in self.dictOfEdges[node].keys():
                self.minValue = min(self.minValue, self.dictOfEdges[node][neigh])
                self.dfsRec(neigh)
        return


    def minScore(self, n: int, roads: list[list[int]]) -> int:
        self.dictOfEdges = {}
        self.minValue = float('inf')
        self.visited = set()

        for (start, end, weight) in roads:

            if start not in self.dictOfEdges:
                self.dictOfEdges[start] = {end:weight}
            else:
                self.dictOfEdges[start][end] = weight

            if end not in self.dictOfEdges:
                self.dictOfEdges[end] = {start:weight}
            else:
                self.dictOfEdges[end][start] = weight
        
        self.dfsRec(1)

        return self.minValue


sol = Solution()
sol.minScore(4, [[1,2,9],[2,3,6],[2,4,5],[1,4,7]])

