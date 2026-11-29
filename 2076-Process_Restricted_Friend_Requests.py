class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        base = list(range(n))
        def find(x):
            while base[x] != x:
                base[x] = base[base[x]]
                x = base[x]
            return x
        result = []
        for u, v in requests:
            bu, bv = find(u), find(v)
            safe = True
            if bu != bv:
                for x, y in restrictions:
                    px, py = find(x), find(y)
                    if (px == bu and py == bv) or (px == bv and py == bu):
                        safe = False
                        break
                if safe:
                    base[bu] = bv
            result.append(safe)
        return result