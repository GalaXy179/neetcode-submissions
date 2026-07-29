class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lis=list(s)
        lit=list(t)
        lis.sort()
        lit.sort()
        print(lis,lit)
        if lis==lit:
            return True
        else:
            return False
        