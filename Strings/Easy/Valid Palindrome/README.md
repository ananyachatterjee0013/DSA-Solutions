# Valid Palindrome

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python3 |
| **Solved On** | December 31, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/valid-palindrome/) |
| **Runtime** | 6 ms |
| **Memory** | 19.9 MB |

## Problem Description

<p>A phrase is a <strong>palindrome</strong> if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.</p>

<p>Given a string <code>s</code>, return <code>true</code><em> if it is a <strong>palindrome</strong>, or </em><code>false</code><em> otherwise</em>.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> s = "A man, a plan, a canal: Panama"
<strong>Output:</strong> true
<strong>Explanation:</strong> "amanaplanacanalpanama" is a palindrome.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> s = "race a car"
<strong>Output:</strong> false
<strong>Explanation:</strong> "raceacar" is not a palindrome.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre><strong>Input:</strong> s = " "
<strong>Output:</strong> true
<strong>Explanation:</strong> s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 2 * 10<sup>5</sup></code></li>
	<li><code>s</code> consists only of printable ASCII characters.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: [Python 3] Two solutions || beats 99% || 33ms
**Author**: [@yourick](https://leetcode.com/yourick/)
**Upvotes**: 130 👍
**Link**: [View Original Post](https://leetcode.com/problems/valid-palindrome/solutions/3864359/)

---

##### Solution using operator `~`:
```python3 []
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = [c.lower() for c in s if c.isalnum()]
        return all (s[i] == s[~i] for i in range(len(s)//2))
```
###### Operator `~` is the bitwise NOT operator. It performs [logical negation](https://en.wikipedia.org/wiki/Negation) on a given number by flipping all of its bits: `~x == -x-1` , `~0 == -1`, `~1 == -2` and etc.
![not.gif](https://assets.leetcode.com/users/images/e85a01e6-8b18-419b-a5e6-d2d7ddba9ecd_1691563189.9074256.gif)

![Screenshot 2023-08-04 at 22.24.01.png](https://assets.leetcode.com/users/images/f00cfabe-0d1e-41ff-b073-05cf874122b6_1691177105.102351.png)

---


##### Solution using two pointers:
```python3 []
class Solution:
    def isPalindrome(self, s: str) -> bool:
        i, j = 0, len(s) - 1
        while i < j:
            while i < j and not s[i].isalnum(): i += 1
            while i < j and not s[j].isalnum(): j -= 1

            if s[i].lower() != s[j].lower(): return False
            i += 1
            j -= 1

        return True
```

---


#### Problems to practise using operator `~`
[344. Reverse String](https://leetcode.com/problems/reverse-string/description/)
```python3 []
class Solution:
    def reverseString(self, s: List[str]) -> None:
        for i in range(len(s)//2):
            s[i], s[~i] = s[~i], s[i]
```
[1572. Matrix Diagonal Sum](https://leetcode.com/problems/matrix-diagonal-sum/description/)
~ using to traverse by matrix antidiagonal (the second diagonal)
```python3 []
class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        res = 0
        for i in range(len(mat)):
            res = res + mat[i][i] + mat[i][~i]

        if (len(mat)) % 2:
            mid = len(mat)//2
            res -= mat[mid][mid]
        
        return res
```




</details>
