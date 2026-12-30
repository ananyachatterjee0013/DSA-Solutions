class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        n=0
        for i in arr:
            d[i]=d.get(i,0)+1
        for j in d:
            if d[j]==1:
                n+=1
            if n==k:
                return j
        else:
            return ""