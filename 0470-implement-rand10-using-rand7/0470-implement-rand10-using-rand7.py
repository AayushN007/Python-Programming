class Solution:
    def rand10(self):
        while True:
            x = rand7() - 1
            y = rand7() - 1
            res = x + y*7      # + z*7 for 3D, so on
            if res < 40: break # exit controlled loop

        return res % 10 + 1