# MIT557 - Data Structures and Algorithms - Elective Notes

## Course Overview

**Credits:** 3  
**Course Type:** Elective  
**Prerequisites:** Programming fundamentals

This course covers fundamental data structures and algorithms including arrays, linked lists, trees, graphs, sorting, searching, hashing, and algorithm analysis.

---

## Unit 1: Algorithm Analysis

**Asymptotic Notation:**

| Notation | Bound | Example |
|----------|-------|---------|
| O (Big-O) | Upper bound | O(n²) |
| Ω (Omega) | Lower bound | Ω(n) |
| Θ (Theta) | Tight bound | Θ(n) |

**Common Time Complexities:**
```
O(1)    - Constant: Array access
O(log n) - Logarithmic: Binary search
O(n)    - Linear: Linear search
O(n log n) - Linearithmic: Merge sort
O(n²)   - Quadratic: Bubble sort
O(2^n)  - Exponential: Fibonacci recursive
O(n!)   - Factorial: Traveling salesman (brute force)
```

## Unit 2: Linear Data Structures

| Structure | Description | Operations | Complexity |
|-----------|-------------|------------|------------|
| Array | Contiguous memory, fixed size | Access O(1), Insert O(n) | O(1) access |
| Linked List | Nodes with pointers (singly, doubly, circular) | Insert O(1), Search O(n) | Dynamic size |
| Stack | LIFO (Last In First Out) | Push/Pop O(1) | Expression evaluation |
| Queue | FIFO (First In First Out) | Enqueue/Dequeue O(1) | BFS, scheduling |

## Unit 3: Trees

**Binary Tree:** Each node has at most 2 children

**Binary Search Tree (BST):**
- Left subtree < Node < Right subtree
- Search/Insert/Delete: O(log n) average, O(n) worst

**Balanced Trees:**
- **AVL Tree:** Maintains |height(left) - height(right)| ≤ 1. Rotations for balancing
- **Red-Black Tree:** Color properties ensure O(log n) operations

**Tree Traversals:**
```
Inorder:   Left → Root → Right  (sorted order for BST)
Preorder:  Root → Left → Right  (tree copy)
Postorder: Left → Right → Root  (tree deletion)
Level-order: BFS traversal
```

## Unit 4: Graphs

**Representation:**
- Adjacency Matrix: V×V matrix, O(V²) space
- Adjacency List: V lists, O(V+E) space

**Traversals:**
- **BFS:** Queue, shortest path, O(V+E)
- **DFS:** Stack/Recursive, cycle detection, O(V+E)

**Shortest Path Algorithms:**

| Algorithm | Type | Complexity | Use |
|-----------|------|------------|-----|
| Dijkstra | Single source, non-negative weights | O(V²) or O(E log V) | Routing |
| Bellman-Ford | Single source, negative weights | O(VE) | Negative edges |
| Floyd-Warshall | All pairs | O(V³) | Dense graphs |
| A* | Heuristic guided | Variable | Pathfinding |

**Minimum Spanning Tree:**
- Kruskal: Sort edges → Union-Find, O(E log E)
- Prim: Grow from vertex, O(V²) or O(E log V)

## Unit 5: Sorting Algorithms

| Algorithm | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Heap | O(n log n) | O(n log n) | O(n log n) | O(1) | No |
| Counting | O(n+k) | O(n+k) | O(n+k) | O(k) | Yes |
| Radix | O(dn) | O(dn) | O(dn) | O(n) | Yes |

**QuickSort Partition (Hoare vs Lomuto):**
```
Lomuto: pivot = last element, i = low-1
  for j = low to high-1:
    if arr[j] < pivot: i++, swap(arr[i], arr[j])
  swap(arr[i+1], pivot)
  return i+1

Hoare: pivot = first element, i=low-1, j=high+1
  while True:
    do i++; while arr[i] < pivot
    do j--; while arr[j] > pivot
    if i >= j: return j
    swap(arr[i], arr[j])
```

## Unit 6: Hashing

**Hash Functions:**
- Division method: h(k) = k mod m
- Multiplication: h(k) = ⌊m(kA mod 1)⌋

**Collision Resolution:**
- **Chaining:** Linked list at each slot
- **Open Addressing:** Linear probing, quadratic probing, double hashing

**Load Factor (α) = n/m (n keys, m slots)**
- Chaining: Search O(1+α)
- Open addressing: Search O(1/(1-α))

---

## Important for TU Exams

**Common Algorithms to Implement:**
1. Merge Sort / Quick Sort
2. Binary Search
3. BFS and DFS on Graph
4. Dijkstra's Shortest Path
5. Inorder/Preorder/Postorder Tree Traversal
6. Min/Max Heap Operations
7. Linked List Reversal
8. Stack/Queue using Arrays

**Numerical Problems:**
1. Sorting complexity and step-by-step execution
2. BST insertion/deletion
3. Find shortest path in weighted graph
4. Hash table with linear probing
5. AVL tree rotations

---

## References

1. Cormen, T.H. et al. (2009). *Introduction to Algorithms*. MIT Press.
2. Sedgewick, R. & Wayne, K. (2011). *Algorithms*. Addison-Wesley.
3. Knuth, D.E. (1998). *The Art of Computer Programming*. Addison-Wesley.
4. Skiena, S.S. (2020). *The Algorithm Design Manual*. Springer.
