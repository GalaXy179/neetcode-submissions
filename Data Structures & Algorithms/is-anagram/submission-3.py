class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        lis=list(s)
        lit=list(t)
        print(lis.sort(),lit.sort())
        if lis==lit:
            return True
        else:
            return False
        