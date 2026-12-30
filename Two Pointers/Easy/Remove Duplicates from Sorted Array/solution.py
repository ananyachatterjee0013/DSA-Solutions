class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k=1 #k is the count
        i=0
        j=1
        while j<len(nums):
            if nums[j]==nums[i]:
                j+=1
            elif nums[j]!=nums[i]:
                i+=1
                nums[i]=nums[j]
                j+=1
                k+=1
        return k