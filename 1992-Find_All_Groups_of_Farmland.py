class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        r, c = len(land), len(land[0])
        ans = []
        for i in range(r):
            for j in range(c):
                if land[i][j] == 1 and (i == 0 or land[i-1][j] == 0) and (j == 0 or land[i][j-1] == 0):
                    ri, ci = i, j
                    while ri + 1 < r and land[ri+1][j] == 1:
                        ri += 1
                    while ci + 1 < c and land[i][ci+1] == 1:
                        ci += 1
                    ans.append([i, j, ri, ci])
        return ans