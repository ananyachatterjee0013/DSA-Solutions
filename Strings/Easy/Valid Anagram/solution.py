class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l=[x for x in s]
        for i in range(len(t)):
            if t[i] in l:
                l.remove(t[i])
        if len(s)==len(t) and l==[]:
            return True
        else:
            return False