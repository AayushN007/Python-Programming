class Solution:
    def __init__(self):
        self.x = [0, 1, -1, 0]
        self.y = [1, 0, 0, -1]

    def valid(self, i, j, n, m):
        return i < n and i >= 0 and j < m and j >= 0

    def dfs(self, grid, path, i, j, q, word, flag):
        if flag[0]:
            return
        if q == len(word) - 1:
            flag[0] = True
            return

        path[i][j] = True

        for k in range(4):
            a = i + self.x[k]
            b = j + self.y[k]

            if (self.valid(a, b, len(grid), len(grid[0]))
                and not path[a][b]
                and word[q + 1] == grid[a][b]):
                self.dfs(grid, path, a, b, q + 1, word, flag)

        path[i][j] = False

    def findWords(self, grid: List[List[str]], words: List[str]) -> List[str]:
        path = [[False] * len(grid[0]) for _ in range(len(grid))]
        ans = []

        # Count character frequencies in the board.
        count = [0] * 26
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                count[ord(grid[i][j]) - ord('a')] += 1

        for word in words:
            fq = [0] * 26
            for c in word:
                fq[ord(c) - ord('a')] += 1

            # Skip words requiring more occurrences than the board has.
            p = False
            for c in word:
                if fq[ord(c) - ord('a')] > count[ord(c) - ord('a')]:
                    p = True
                    break

            if p:
                continue

            # Start from the less frequent endpoint.
            temp = word
            if count[ord(word[0]) - ord('a')] > count[ord(word[-1]) - ord('a')]:
                word = word[::-1]

            flag = [False]

            for i in range(len(grid)):
                if flag[0]:
                    break
                for j in range(len(grid[0])):
                    if flag[0]:
                        break
                    if grid[i][j] == word[0]:
                        self.dfs(grid, path, i, j, 0, word, flag)
                        if flag[0]:
                            ans.append(temp)

        return ans