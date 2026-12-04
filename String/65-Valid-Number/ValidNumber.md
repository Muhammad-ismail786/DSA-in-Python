# 65. Valid Number

## Intuition

My first thought is to traverse the string character by character and validate each character according to the rules of a valid number.

We use three boolean variables:

- `num`: Checks whether a digit has been found.
- `exp`: Checks whether an exponent (`e` or `E`) has appeared.
- `dot`: Checks whether a decimal point has appeared.

## Approach

1. Traverse the string from left to right using `enumerate()`.
2. If the character is a digit, set `num = True`.
3. Allow `+` or `-` only at the beginning or immediately after `e/E`.
4. Allow a decimal point only once and before the exponent.
5. Allow `e/E` only once and only after a digit.
6. Return `False` if any invalid character or condition is found.
7. Finally, return `num` to ensure the number ends with a digit.

## Complexity

- Time complexity: \(O(n)\)
- Space complexity: \(O(1)\)

## Code

### Python

```python
class Solution(object):
    def isNumber(self, s):
        num = False
        exp = False
        dot = False

        for i, c in enumerate(s):
            if c.isdigit():
                num = True

            elif c == '+' or c == '-':
                if i != 0 and s[i - 1] not in ('e', 'E'):
                    return False
                num = False

            elif c == '.':
                if dot or exp:
                    return False
                dot = True

            elif c == 'e' or c == 'E':
                if exp or not num:
                    return False
                exp = True
                num = False

            else:
                return False

        return num
```

### Python3

```python
class Solution:
    def isNumber(self, s: str) -> bool:
        num = False
        exp = False
        dot = False

        for i, c in enumerate(s):
            if c.isdigit():
                num = True

            elif c == '+' or c == '-':
                if i != 0 and s[i - 1] not in ('e', 'E'):
                    return False
                num = False

            elif c == '.':
                if dot or exp:
                    return False
                dot = True

            elif c == 'e' or c == 'E':
                if exp or not num:
                    return False
                exp = True
                num = False

            else:
                return False

        return num
```
