class Solution:
    def addToArrayForm(self, num: list[int], k: int) -> list[int]:
        total=0
        for i in num:
            total= total*10 + i
        total=total+k
        l=[]
        while total>0:
            n=total%10
            total=total//10
            l.append(n)
        l.reverse()
        return l