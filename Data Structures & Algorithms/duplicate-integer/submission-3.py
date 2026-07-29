class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        li2=[]
        for i in nums:
            if i in li2:
                return True
            else:
                li2.append(i)
        return False

            
        