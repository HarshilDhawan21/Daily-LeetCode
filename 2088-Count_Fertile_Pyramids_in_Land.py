class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            total, prev = 0, g[0]
            for row in g[1:]:
                cur = row[:]
                for col in range(1, len(row) - 1):
                    if row[col]:
                        cur[col] = min(prev[col-1], prev[col], prev[col+1]) + 1
                        total += cur[col] - 1
                prev = cur
            return total
        return count(grid) + count(grid[::-1])