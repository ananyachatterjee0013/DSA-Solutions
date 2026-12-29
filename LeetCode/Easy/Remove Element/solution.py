class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        i=0
        k=0
        for j in range(len(nums)):
            if nums[j]==val:
                pass
            elif nums[j]!=val:
                nums[i]=nums[j]
                i+=1
                k+=1
        return k