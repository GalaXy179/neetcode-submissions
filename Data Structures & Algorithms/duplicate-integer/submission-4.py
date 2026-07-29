class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict1={}
        for i in nums:
            if i in dict1.keys():
                dict1[i]+=1
            else:
                dict1[i]=1
        print(dict1)
        if sum(dict1.values())==len(dict1):
            return False
        else:
            return True
            