
# 60. Permutation Sequence

**Difficulty:** Hard

**Topics:** Math, Combinatorics

**Languages:** C++, Python, Python3

## Intuition

Instead of generating all possible permutations, we directly find the kth permutation using factorial mathematics.

Each position has a fixed number of possible permutations. We use factorial to determine which number should be selected at each position.

## Approach

1. Create a list containing numbers from 1 to n.
2. Calculate the factorial of (n-1).
3. Convert k into zero-based indexing by subtracting 1.
4. Divide k by factorial to find the index of the next digit.
5. Add the selected digit to the answer.
6. Remove the selected digit from the list using pop().
7. Update k using the modulo operator.
8. Divide factorial by the remaining list size.
9. Repeat until all digits are selected.

## Complexity

- **Time Complexity:** O(n²) — Removing elements from a Python list takes O(n) time.
- **Space Complexity:** O(n) — We use a list to store numbers and a string for the result.

## Example

**Input:**
```text
n = 3, k = 3
```

**Output:**
```text
"213"
```

## Python Code

```python
class Solution(object):
    def getPermutation(self, n, k):
        nums = []
        fact = 1

        for i in range(1, n):
            fact *= i
            nums.append(i)

        nums.append(n)

        k -= 1
        ans = ""

        while True:
            index = k // fact
            ans += str(nums[index])

            nums.pop(index)

            if not nums:
                break

            k %= fact
            fact //= len(nums)

        return ans
```

## Python3 Code

```python
class Solution:
    def getPermutation(self, n: int, k: int) -> str:

        nums = []
        fact = 1

        for i in range(1, n):
            fact *= i
            nums.append(i)

        nums.append(n)

        k -= 1
        ans = ""

        while True:
            index = k // fact
            ans += str(nums[index])

            nums.pop(index)

            if not nums:
                break

            k %= fact
            fact //= len(nums)

        return ans
```
