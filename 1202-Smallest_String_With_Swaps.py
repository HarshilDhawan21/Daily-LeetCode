class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        def xyz(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for a, b in pairs:
            parent[xyz(a)] = xyz(b)
        groups = defaultdict(list)
        for i in range(n):
            groups[xyz(i)].append(i)
        ans = [''] * n
        for ind in groups.values():
            char = sorted(s[i] for i in ind)
            for i, c in zip(ind, char):
                ans[i] = c
        return ''.join(ans)