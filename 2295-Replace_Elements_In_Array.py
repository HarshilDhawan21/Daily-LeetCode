class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        maps = {v: i for i, v in enumerate(nums)}
        for a, b in operations:
            i = maps.pop(a)
            nums[i] = b
            maps [b] = i
        return nums     