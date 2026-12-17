class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        end, st = [1] * n, [1] * n
        for i in range(1, n):
            if i > 1 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                end[i] = end[i-1] + 1
            else:
                end[i] = 2
        for i in range(n-2, -1, -1):
            if i < n-2 and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                st[i] = st[i+1] + 1
            else:
                st[i] = 2
        ans = max(end)
        for i in range(n):
            if i > 0:
                ans = max(ans, end[i-1] + 1)
            if i < n-1:
                ans = max(ans, st[i+1] + 1)
            if 0 < i < n-1:
                diff = nums[i+1] - nums[i-1]
                if diff % 2:
                    continue
                d = diff // 2
                left = end[i-1] if i > 1 and nums[i-1] - nums[i-2] == d else 1
                right = st[i+1] if i < n-2 and nums[i+2] - nums[i+1] == d else 1
                ans = max(ans, left + 1 + right)
        return ans