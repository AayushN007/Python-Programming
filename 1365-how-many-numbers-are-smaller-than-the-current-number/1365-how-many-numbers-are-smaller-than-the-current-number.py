class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        s_nums=sorted(nums)
        res=[]
        for i in range(len(nums)):
            ind=s_nums.index(nums[i])
            res.append(ind)
        return res
            
