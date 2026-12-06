class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph = defaultdict(list)
        d = defaultdict(int) 
        for start, end in pairs:
            graph[start].append(end)
            d[start] += 1
            d[end] -= 1
        st = pairs[0][0]
        for node in d:
            if d[node] == 1:
                st = node
                break
        stk, order = [st], []
        while stk:
            while graph[stk[-1]]:
                stk.append(graph[stk[-1]].pop())
            order.append(stk.pop())
        order.reverse()
        return [[order[i], order[i + 1]] for i in range(len(order) - 1)]