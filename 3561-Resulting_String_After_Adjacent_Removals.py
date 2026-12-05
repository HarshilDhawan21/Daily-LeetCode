class Solution:
    def resultingString(self, s: str) -> str:
        lst = []
        for i in s:
            if lst and abs(ord(lst[-1]) - ord(i)) in (1, 25):
                lst.pop()
            else:
                lst.append(i)
        return "".join(lst)