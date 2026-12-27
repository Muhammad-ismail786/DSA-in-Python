
import heapq

class Solution(object):

    def getSkyline(self, buildings):
        """
        :type buildings: List[List[int]]
        :rtype: List[List[int]]
        """

        events = []

        # Create building start and end events
        for left, right, height in buildings:
            events.append((left, -height, right))
            events.append((right, 0, 0))

        # Sort all events
        events.sort()

        # Max Heap: (-height, right)
        heap = [(0, float('inf'))]

        result = []

        # Process all events
        for x, height, right in events:

            # Building starts
            if height < 0:
                heapq.heappush(heap, (height, right))

            # Remove expired buildings
            while heap and heap[0][1] <= x:
                heapq.heappop(heap)

            # Current maximum height
            current_height = -heap[0][0]

            # Add key point if height changes
            if not result or result[-1][1] != current_height:
                result.append([x, current_height])

        return result

def main():

    solution = Solution()

    # Example 1
    buildings1 = [
        [2, 9, 10],
        [3, 7, 15],
        [5, 12, 12],
        [15, 20, 10],
        [19, 24, 8]
    ]

    expected1 = [
        [2, 10],
        [3, 15],
        [7, 12],
        [12, 0],
        [15, 10],
        [20, 8],
        [24, 0]
    ]

    result1 = solution.getSkyline(buildings1)

    print("Example 1:")
    print("Output:  ", result1)
    print("Expected:", expected1)
    print("Status:  ", "PASSED" if result1 == expected1 else "FAILED")

    print()

    # Example 2
    buildings2 = [
        [0, 2, 3],
        [2, 5, 3]
    ]

    expected2 = [
        [0, 3],
        [5, 0]
    ]

    result2 = solution.getSkyline(buildings2)

    print("Example 2:")
    print("Output:  ", result2)
    print("Expected:", expected2)
    print("Status:  ", "PASSED" if result2 == expected2 else "FAILED")

if __name__ == "__main__":
    main()
