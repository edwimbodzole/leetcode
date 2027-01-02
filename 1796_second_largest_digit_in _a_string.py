class Solution:
    def secondHighest(self, s: str) -> int:
        r = set(())
        for c in s:
            if c.isdigit():
                r.add(int(c))

        if len(r) >= 2:
            return sorted(r, reverse = True)[1]
        return -1
