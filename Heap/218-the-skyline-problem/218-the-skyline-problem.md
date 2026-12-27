# 218. The Skyline Problem

**Difficulty:** Hard

**Topics:** Array, Divide and Conquer, Sweep Line, Heap (Priority Queue), Sorting

**Approach:** Sweep Line Algorithm + Max Heap

## Intuition

The main idea is to find the outer contour of all buildings by tracking the maximum active building height as we move from left to right along the x-axis.

Each building contains three values: left coordinate, right coordinate, and height.

We use the Sweep Line Algorithm to process building start and end events in sorted order.

A Max Heap helps us efficiently maintain the tallest active building.

Whenever the maximum height changes, we add a new key point to the skyline.

## Approach

1. **Create Events:**
   - For every building, create a start event `(left, -height, right)`.
   - Create an end event `(right, 0, 0)`.
   - Negative heights distinguish building start events.

2. **Sort Events:**
   - Sort all events by their x-coordinate.
   - When multiple events share the same x-coordinate, sorting ensures building starts are processed before end events.

3. **Initialize Max Heap:**
   - Use Python's `heapq` module.
   - Store `(-height, right)` in the heap because Python's heapq implements a Min Heap.
   - Insert `(0, infinity)` to represent the ground level.

4. **Process Events:**
   - When a building starts, insert its negative height and right coordinate into the heap.
   - Remove expired buildings whose right coordinate is less than or equal to the current x-coordinate.
   - The heap's top element represents the tallest active building.

5. **Build the Skyline:**
   - Calculate the current maximum height.
   - Compare it with the previous skyline height.
   - If the height changes, add `[x, current_height]` to the result.

6. **Return Result:**
   - Return all skyline key points.

## Complexity

- **Time complexity:** $$O(n \log n)$$
  - Creating events takes O(n).
  - Sorting 2n events takes O(n log n).
  - Each building is inserted and removed from the heap at most once, giving O(n log n) total heap operations.

- **Space complexity:** $$O(n)$$
  - The events array, heap, and result array require linear space.

## Code

```python
import heapq


class Solution(object):

    def getSkyline(self, buildings):
        """
        :type buildings: List[List[int]]
        :rtype: List[List[int]]
        """

        events = []

        for left, right, height in buildings:
            events.append((left, -height, right))
            events.append((right, 0, 0))

        events.sort()

        heap = [(0, float('inf'))]

        result = []

        for x, height, right in events:

            if height < 0:
                heapq.heappush(heap, (height, right))

            while heap and heap[0][1] <= x:
                heapq.heappop(heap)

            current_height = -heap[0][0]

            if not result or result[-1][1] != current_height:
                result.append([x, current_height])

        return result
