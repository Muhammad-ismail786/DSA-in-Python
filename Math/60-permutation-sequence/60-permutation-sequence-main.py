
def getPermutation(n, k):

    nums = []
    fact = 1

    # Create numbers and calculate factorial
    for i in range(1, n):
        fact *= i
        nums.append(i)

    nums.append(n)

    # Convert k into zero-based indexing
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


def main():

    n = int(input("Enter n: "))
    k = int(input("Enter k: "))

    result = getPermutation(n, k)

    print("Kth Permutation:", result)


if __name__ == "__main__":
    main()
