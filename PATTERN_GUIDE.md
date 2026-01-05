# DSA Pattern Recognition Guide

## How to Identify Which Pattern to Use

---

## 1. TWO POINTERS

### When to Use:

- Array is **sorted** or you can sort it
- Need to find **pair/triplet** with specific sum
- Need to **remove/compare** elements from both ends
- **Partitioning** problems

### Clues in Problem:

- "Find pair/triplet that..."
- "Remove duplicates"
- "Reverse in place"
- "Partition array"
- Array is sorted

### Template:

```python
def two_pointers(arr):
    left, right = 0, len(arr) - 1

    while left < right:
        # Process current pair
        if condition:
            # Found answer
            return result
        elif current < target:
            left += 1  # Need larger value
        else:
            right -= 1  # Need smaller value
```

### Example Problems:

- Two Sum II (sorted array)
- 3Sum
- Container With Most Water
- Valid Palindrome

---

## 2. SLIDING WINDOW

### When to Use:

- Need to find **subarray/substring**
- With specific **condition** (sum, length, characters)
- Answer is **contiguous** elements

### Clues in Problem:

- "Longest/shortest/maximum subarray/substring"
- "Contiguous elements"
- "Window of size K"

### Types:

#### Fixed Window:

```python
def fixed_window(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum

    for i in range(k, len(arr)):
        window_sum += arr[i] - arr[i - k]  # Slide window
        max_sum = max(max_sum, window_sum)

    return max_sum
```

#### Variable Window:

```python
def variable_window(arr, target):
    left = 0
    current_sum = 0
    result = float('inf')

    for right in range(len(arr)):
        current_sum += arr[right]  # Expand

        while current_sum >= target:  # Contract when valid
            result = min(result, right - left + 1)
            current_sum -= arr[left]
            left += 1

    return result
```

### Example Problems:

- Maximum Sum Subarray of Size K
- Longest Substring Without Repeating Characters
- Minimum Window Substring
- Max Consecutive Ones III

---

## 3. FAST & SLOW POINTERS

### When to Use:

- **Linked list** problems
- Detect **cycles**
- Find **middle** element
- Find **k-th element** from end

### Clues in Problem:

- "Linked list cycle"
- "Find middle of linked list"
- "N-th node from end"

### Template:

```python
def fast_slow(head):
    slow = fast = head

    while fast and fast.next:
        slow = slow.next        # Move 1 step
        fast = fast.next.next   # Move 2 steps

        if slow == fast:  # Cycle detected
            return True

    return False
```

### Example Problems:

- Linked List Cycle
- Find Middle of Linked List
- Palindrome Linked List
- Happy Number

---

## 4. HASH MAP / SET

### When to Use:

- Need **O(1) lookup**
- **Counting** frequency
- **Checking existence**
- **Grouping** elements

### Clues in Problem:

- "Count occurrences"
- "Find duplicates"
- "Check if exists"
- "Group by..."
- Need better than O(n²)

### Template:

```python
# Counting
def count_elements(arr):
    count = {}
    for num in arr:
        count[num] = count.get(num, 0) + 1
    return count

# Lookup
def two_sum(arr, target):
    seen = {}
    for i, num in enumerate(arr):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
```

### Example Problems:

- Two Sum
- Group Anagrams
- Top K Frequent Elements
- Contains Duplicate

---

## 5. PREFIX SUM

### When to Use:

- Multiple **range sum queries**
- **Subarray sum** problems
- Need **O(1) range queries**

### Clues in Problem:

- "Subarray sum equals K"
- "Range sum query"
- "Number of subarrays with sum..."

### Template:

```python
def prefix_sum(arr):
    prefix = [0] * (len(arr) + 1)

    # Build prefix sum
    for i in range(len(arr)):
        prefix[i + 1] = prefix[i] + arr[i]

    # Range sum [i, j] = prefix[j+1] - prefix[i]
    return prefix

# With hash map for subarray sum
def subarray_sum_k(arr, k):
    count = 0
    curr_sum = 0
    prefix_sums = {0: 1}  # sum: frequency

    for num in arr:
        curr_sum += num
        if curr_sum - k in prefix_sums:
            count += prefix_sums[curr_sum - k]
        prefix_sums[curr_sum] = prefix_sums.get(curr_sum, 0) + 1

    return count
```

### Example Problems:

- Subarray Sum Equals K
- Continuous Subarray Sum
- Range Sum Query

---

## 6. MERGE INTERVALS

### When to Use:

- Dealing with **intervals/ranges**
- Need to **merge overlapping** intervals
- **Insert** new interval
- Count **non-overlapping** intervals

### Clues in Problem:

- "Merge intervals"
- "Overlapping intervals"
- "Meeting rooms"
- Given array of [start, end]

### Template:

```python
def merge_intervals(intervals):
    if not intervals:
        return []

    # Sort by start time
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]

    for interval in intervals[1:]:
        if interval[0] <= merged[-1][1]:  # Overlap
            # Merge
            merged[-1][1] = max(merged[-1][1], interval[1])
        else:
            merged.append(interval)

    return merged
```

### Example Problems:

- Merge Intervals
- Insert Interval
- Meeting Rooms II
- Non-overlapping Intervals

---

## 7. BINARY SEARCH

### When to Use:

- Array is **sorted** (or rotated sorted)
- Search in **O(log n)**
- **Search space is monotonic**
- Find **minimum/maximum** that satisfies condition

### Clues in Problem:

- "Sorted array"
- "Find element in O(log n)"
- "Minimum capacity that..."
- "Maximum pages that..."

### Templates:

#### Classic Binary Search:

```python
def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
```

#### Binary Search on Answer:

```python
def min_capacity(arr, max_days):
    left, right = max(arr), sum(arr)

    while left < right:
        mid = left + (right - left) // 2

        if can_fit(arr, mid, max_days):
            right = mid  # Try smaller capacity
        else:
            left = mid + 1  # Need more capacity

    return left
```

### Example Problems:

- Binary Search
- Search in Rotated Sorted Array
- Koko Eating Bananas
- Capacity To Ship Packages

---

## 8. TREE DFS

### When to Use:

- **Tree/graph** traversal
- Need to explore **all paths**
- **Recursive** solution natural
- Need **path information**

### Clues in Problem:

- "Path from root to leaf"
- "Sum of all paths"
- "Maximum depth"
- Tree problems in general

### Template:

```python
def dfs(root):
    if not root:
        return base_case

    # Process current node
    left = dfs(root.left)
    right = dfs(root.right)

    # Combine results
    return combine(current, left, right)

# With path tracking
def dfs_with_path(root, path, result):
    if not root:
        return

    path.append(root.val)

    if not root.left and not root.right:  # Leaf
        result.append(path[:])  # Save path

    dfs_with_path(root.left, path, result)
    dfs_with_path(root.right, path, result)

    path.pop()  # Backtrack
```

### Example Problems:

- Maximum Depth of Binary Tree
- Path Sum
- Binary Tree Maximum Path Sum
- Lowest Common Ancestor

---

## 9. TREE BFS

### When to Use:

- Need **level-order** traversal
- **Shortest path** in tree
- Process tree **level by level**

### Clues in Problem:

- "Level order traversal"
- "Right side view"
- "Zigzag level order"
- "Minimum depth"

### Template:

```python
from collections import deque

def bfs(root):
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        level = []

        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(level)

    return result
```

### Example Problems:

- Binary Tree Level Order Traversal
- Binary Tree Right Side View
- Minimum Depth of Binary Tree
- Maximum Width of Binary Tree

---

## 10. GRAPH DFS/BFS

### When to Use:

- **Connected components**
- **Cycle detection**
- **Path finding**
- **Topological sort**

### Clues in Problem:

- "Number of islands"
- "Connected components"
- "Course schedule"
- "Word ladder" (shortest path → BFS)

### Templates:

#### DFS:

```python
def dfs_graph(graph, start, visited=None):
    if visited is None:
        visited = set()

    visited.add(start)

    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs_graph(graph, neighbor, visited)

    return visited
```

#### BFS:

```python
from collections import deque

def bfs_graph(graph, start):
    visited = {start}
    queue = deque([start])

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return visited
```

### Example Problems:

- Number of Islands (DFS)
- Course Schedule (DFS - cycle detection)
- Word Ladder (BFS - shortest path)
- Clone Graph

---

## 11. BACKTRACKING

### When to Use:

- Generate **all combinations/permutations**
- Need to **explore all possibilities**
- Can **prune** invalid paths
- "Decision tree" problems

### Clues in Problem:

- "All possible combinations"
- "Generate all permutations"
- "N-Queens"
- "Sudoku solver"

### Template:

```python
def backtrack(path, options, result):
    # Base case: found valid solution
    if is_valid_solution(path):
        result.append(path[:])  # Save copy
        return

    for option in options:
        # Choose
        path.append(option)

        # Explore
        backtrack(path, get_next_options(option), result)

        # Unchoose (backtrack)
        path.pop()

# Usage
result = []
backtrack([], initial_options, result)
```

### Example Problems:

- Subsets
- Permutations
- Combination Sum
- N-Queens

---

## 12. DYNAMIC PROGRAMMING

### When to Use:

- **Overlapping subproblems**
- **Optimal substructure**
- Counting **number of ways**
- **Minimizing/maximizing** something

### Clues in Problem:

- "Maximum/minimum"
- "Count number of ways"
- "Longest/shortest"
- Can break into smaller subproblems

### Types & Templates:

#### 1D DP:

```python
def dp_1d(n):
    dp = [0] * (n + 1)
    dp[0] = base_case

    for i in range(1, n + 1):
        dp[i] = transition(dp, i)

    return dp[n]
```

#### 2D DP:

```python
def dp_2d(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Initialize base cases
    for i in range(m + 1):
        dp[i][0] = init_value

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = transition(dp, i, j)

    return dp[m][n]
```

### Example Problems:

- Climbing Stairs (1D)
- House Robber (1D)
- Longest Common Subsequence (2D)
- Edit Distance (2D)

---

## 13. GREEDY

### When to Use:

- **Local optimum** → global optimum
- Can prove greedy choice is safe
- Usually with **sorting** first

### Clues in Problem:

- "Minimum/maximum"
- "Activity selection"
- "Jump game"
- Interval problems

### Template:

```python
def greedy(arr):
    # Usually sort first
    arr.sort(key=lambda x: some_criteria)

    result = 0
    for item in arr:
        if is_valid(item):
            # Make greedy choice
            result += item

    return result
```

### Example Problems:

- Jump Game
- Gas Station
- Partition Labels
- Meeting Rooms

---

## 14. MONOTONIC STACK

### When to Use:

- "Next **greater/smaller** element"
- "Nearest **larger/smaller** on left/right"
- Need to find elements in **increasing/decreasing** order

### Clues in Problem:

- "Next greater element"
- "Stock span"
- "Largest rectangle"

### Template:

```python
def next_greater(arr):
    stack = []  # Store indices or values
    result = [-1] * len(arr)

    for i in range(len(arr)):
        # Maintain decreasing stack for next greater
        while stack and arr[i] > arr[stack[-1]]:
            idx = stack.pop()
            result[idx] = arr[i]

        stack.append(i)

    return result
```

### Example Problems:

- Daily Temperatures
- Next Greater Element
- Largest Rectangle in Histogram
- Trapping Rain Water

---

## 15. HEAP / PRIORITY QUEUE

### When to Use:

- Need **K-th largest/smallest**
- **Merge K sorted** lists/arrays
- **Top K** elements
- Need **continuous median**

### Clues in Problem:

- "K-th largest/smallest"
- "Top K frequent"
- "Merge K sorted"
- "Median of stream"

### Template:

```python
import heapq

# Min heap (default in Python)
def kth_largest(arr, k):
    heap = []

    for num in arr:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)  # Remove smallest

    return heap[0]  # K-th largest

# Max heap (negate values)
def kth_smallest_max_heap(arr, k):
    heap = [-x for x in arr[:k]]
    heapq.heapify(heap)

    for num in arr[k:]:
        if -num > heap[0]:
            heapq.heapreplace(heap, -num)

    return -heap[0]
```

### Example Problems:

- Kth Largest Element
- Top K Frequent Elements
- Merge K Sorted Lists
- Find Median from Data Stream

---

## Quick Pattern Selection Flowchart

```
Is it a tree/graph problem?
├─ Yes → DFS/BFS
│   ├─ Need all paths? → DFS
│   ├─ Shortest path? → BFS
│   └─ Level order? → BFS
│
└─ No → Is it an array?
    ├─ Sorted? → Binary Search or Two Pointers
    ├─ Find subarray? → Sliding Window
    ├─ Find pair/triplet? → Two Pointers + Hash Map
    ├─ All combinations? → Backtracking
    ├─ Optimize something? → DP or Greedy
    ├─ Next greater/smaller? → Monotonic Stack
    ├─ K-th element? → Heap
    └─ Count/lookup? → Hash Map
```

---

## Common Problem-Pattern Mappings

| Problem Type              | Pattern                 |
| ------------------------- | ----------------------- |
| Pair with target sum      | Two Pointers / Hash Map |
| Longest/shortest subarray | Sliding Window          |
| Subarray sum equals K     | Prefix Sum + Hash Map   |
| Linked list cycle         | Fast & Slow Pointers    |
| Tree traversal            | DFS / BFS               |
| All combinations          | Backtracking            |
| Shortest path             | BFS / Dijkstra          |
| Optimization problem      | DP / Greedy             |
| Next greater element      | Monotonic Stack         |
| K-th largest              | Heap                    |
| Overlapping intervals     | Merge Intervals         |
| Topological order         | DFS / BFS               |

---

Use this guide before solving each problem to identify the pattern! 🎯
