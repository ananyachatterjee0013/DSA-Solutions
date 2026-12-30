class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s.strip()
        s1=""
        i=-1
        while i>-(len(s)+1):
            s1=s1+s[i]
            if s[i]==" ":
                break
            i=i-1
        s1=s1.strip()
        return len(s1)
