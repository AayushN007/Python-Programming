class Solution:
    def mostFrequent(self, nums: List[int], key: int) -> int:
        cnt = 0
        a = []
        for i in range(len(nums) - 1):
            if nums[i] == key:
                a.append(nums[i + 1])
        mx = 0
        y = 0
        for i in range(len(a)):
            cnt = 0
            for j in range(len(a)):
                if a[i] == a[j]:
                    cnt += 1
            if cnt > mx:
                mx = cnt
                y = a[i]
        return y