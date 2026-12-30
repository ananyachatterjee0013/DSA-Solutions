class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        n=0
        rev=0
        y=x 
        while x>0:
            n=x%10
            x=x//10
            rev=rev*10+n
        if rev==y:
            return True
        else:
            return False  