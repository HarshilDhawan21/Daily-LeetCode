class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        itemg = defaultdict(list)
        grp = defaultdict(list)
        itemin = [0] * n
        grpin = [0] * m
        for item in range(n):
            for prev in beforeItems[item]:
                itemg[prev].append(item)
                itemin[item] += 1
                if group[prev] != group[item]:
                    grp[group[prev]].append(group[item])
                    grpin[group[item]] += 1
        def sort(size, graph, indegree):
            queue = deque(x for x in range(size) if indegree[x] == 0)
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in graph[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == size else []
        item_order = sort(n, itemg, itemin)
        group_order = sort(m, grp, grpin)
        if not item_order or not group_order:
            return []
        items_in_group = defaultdict(list)
        for item in item_order:
            items_in_group[group[item]].append(item)
        ans = []
        for g in group_order:
            ans.extend(items_in_group[g])
        return ans