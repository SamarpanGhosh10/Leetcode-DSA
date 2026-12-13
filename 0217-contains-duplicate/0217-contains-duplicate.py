class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        s=set()
        if len(set(nums))-len(nums)==0:
            return False
        else:
            return True
