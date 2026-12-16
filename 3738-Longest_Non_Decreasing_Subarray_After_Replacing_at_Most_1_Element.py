class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        end, st = [1] * n, [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                end[i] = end[i-1] + 1
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                st[i] = st[i+1] + 1
        ans = 1
        for i in range(n):
            left = end[i-1] if i > 0 else 0
            right = st[i+1] if i < n-1 else 0
            ans = max(ans, left + 1, right + 1)
            if 0 < i < n-1 and nums[i-1] <= nums[i+1]:
                ans = max(ans, left + 1 + right)
        return ans