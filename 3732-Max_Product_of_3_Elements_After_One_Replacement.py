class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        sizes = sorted([abs(x) for x in nums], reverse=True)
        return sizes[0] * sizes[1] * 100000