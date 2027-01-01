# Reverse Vowels of a String

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python3 |
| **Solved On** | January 2, 2027 |
| **Link** | [View Problem](https://leetcode.com/problems/reverse-vowels-of-a-string/) |
| **Runtime** | 14 ms |
| **Memory** | 20.6 MB |

## Approach

Approach:

Mistakes & Important Learnings:

1. Infinite Loop – Missing Conditions:
   - Initially, I only handled the case where BOTH `s[i]` and `s[j]` were vowels.
   - I missed the two other possibilities: when the left character (`s[i]`) is a consonant or when the right character (`s[j]`) is a consonant.
   - In these cases, the swapping condition becomes `False`, so neither pointer moves. The same characters are checked repeatedly, resulting in an **infinite loop and TLE**.

2. Correct Pointer Movement:
   - If `s[i]` is not a vowel → increment `i`.
   - If `s[j]` is not a vowel → decrement `j`.
   - If both are vowels → swap them, increment `i` and decrement `j`.
   - Every condition must move at least one pointer to ensure the loop progresses.

3. String Immutability:
   - Python strings cannot be modified directly using index assignment.
   - Convert the string into a list before swapping and use `"".join(s)` to convert it back.

4. Unnecessary Data Structure:
   - Initially considered using a dictionary for vowels.
   - Realised that `"aeiou"` is sufficient because we only need membership checking, not frequency counting or key-value mapping.
   - Use `.lower()` to handle uppercase vowels as well.

General DSA Logic to Remember:

Two Pointers + Conditional Swapping
- Start from opposite ends.
- Skip elements that don't satisfy the required condition.
- Swap when both elements satisfy the condition.
- Move pointers towards each other.
- Check ALL possible conditions to avoid infinite loops.



## Problem Description

<p>Given a string <code>s</code>, reverse only all the vowels in the string and return it.</p>

<p>The vowels are <code>'a'</code>, <code>'e'</code>, <code>'i'</code>, <code>'o'</code>, and <code>'u'</code>, and they can appear in both lower and upper cases, more than once.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = "IceCreAm"</span></p>

<p><strong>Output:</strong> <span class="example-io">"AceCreIm"</span></p>

<p><strong>Explanation:</strong></p>

<p>The vowels in <code>s</code> are <code>['I', 'e', 'e', 'A']</code>. On reversing the vowels, s becomes <code>"AceCreIm"</code>.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">s = "leetcode"</span></p>

<p><strong>Output:</strong> <span class="example-io">"leotcede"</span></p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 3 * 10<sup>5</sup></code></li>
	<li><code>s</code> consist of <strong>printable ASCII</strong> characters.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: Easy Python Solution
**Author**: [@Tanya-1109](https://leetcode.com/Tanya-1109/)
**Upvotes**: 83 👍
**Link**: [View Original Post](https://leetcode.com/problems/reverse-vowels-of-a-string/solutions/4011156/)

---

# Intuition
Two pointer approach

# Approach
Swapping left and right if they are vowels.



# Code
```
class Solution:
    def reverseVowels(self, s: str) -> str:
        s=list(s)
        n=len(s)
        left=0
        right=n-1
        vowels=set(\'AEIOUaeiou\')
        while left<right:
            while left<right and s[left] not in vowels:
                left+=1
            while left<right and s[right] not in vowels:
                right-=1
            s[left],s[right]=s[right],s[left]
            left+=1
            right-=1
        s=\'\'.join(s)
        return s

```
# **PLEASE DO UPVOTE!!!\uD83E\uDD79**

</details>
