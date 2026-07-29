class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        lis=list(s)
        lit=list(t)
        lis.sort()
        lit.sort()
        print(lis,lit)
        if lis==lit:
            return True
        else:
            return False
        