class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = list(hamsters)
        l = len(n)
        c = 0
        for i in range(l):
            if n[i] != 'H':
                continue
            if i > 0 and n[i-1] == 'B':
                continue
            if i + 1 < l and n[i+1] == '.':
                n[i+1] = 'B'
                c += 1
            elif i > 0 and n[i-1] == '.':
                n[i-1] = 'B'
                c += 1
            else:
                return -1
        return c