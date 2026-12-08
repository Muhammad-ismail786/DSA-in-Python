
class Solution:

    def __init__(self):
        self.memo = {}

    def solve(self, s1: str, s2: str) -> bool:

        # Case 1: Both strings are equal
        if s1 == s2:
            return True

        # Case 2: Different character frequencies
        if sorted(s1) != sorted(s2):
            return False

        # Case 3: Check memoization
        key = (s1, s2)

        if key in self.memo:
            return self.memo[key]

        n = len(s1)

        # Try every possible split
        for i in range(1, n):

            # Case 1: Without swapping
            without_swap = (
                self.solve(s1[:i], s2[:i]) and
                self.solve(s1[i:], s2[i:])
            )

            if without_swap:
                self.memo[key] = True
                return True

            # Case 2: With swapping
            with_swap = (
                self.solve(s1[:i], s2[n-i:]) and
                self.solve(s1[i:], s2[:n-i])
            )

            if with_swap:
                self.memo[key] = True
                return True

        self.memo[key] = False
        return False

    def isScramble(self, s1: str, s2: str) -> bool:
        self.memo = {}
        return self.solve(s1, s2)


if __name__ == "__main__":

    sol = Solution()

    s1 = "great"
    s2 = "rgeat"

    print(sol.isScramble(s1, s2))
