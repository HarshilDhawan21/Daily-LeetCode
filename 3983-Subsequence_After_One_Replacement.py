class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        i = j = 0 
        for curr in t:
            if j < n and s[j] == curr:
                j += 1
            j = max(j, i + 1)
            if i < n and s[i] == curr:
                i += 1
        return j >= n