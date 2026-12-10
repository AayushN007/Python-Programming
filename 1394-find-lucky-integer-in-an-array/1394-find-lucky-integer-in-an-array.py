class Solution:
    def findLucky(self, arr):
        # Intuition: count every value with a second loop
        r = -1
        for c in arr:
            count = 0
            for x in arr:
                if x == c:
                    count += 1
            if count == c:
                r = max(r, c)
        return r