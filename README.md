# Python Coding Practice

Daily Python practice on data structures and algorithms, working through the [NeetCode 150](https://neetcode.io/practice) list alongside my data engineering work.

Each problem folder keeps every submission I made, not only the final one. Later submissions usually show a cleaner or more efficient version of my first working solution.

---

## Solutions

### Arrays & Hashing

| Problem | Approach | Time | Space | Code |
|---|---|---|---|---|
| Contains Duplicate | Hash set, return early on first repeat | O(n) | O(n) | [code](Data%20Structures%20%26%20Algorithms/duplicate-integer) |
| Valid Anagram | Character count with a hash map | O(n) | O(1) | [code](Data%20Structures%20%26%20Algorithms/is-anagram) |
| Two Sum | One pass, store each value's index in a hash map | O(n) | O(n) | [code](Data%20Structures%20%26%20Algorithms/two-integer-sum) |
| Group Anagrams | Sorted word as the hash map key | O(m · k log k) | O(m · k) | [code](Data%20Structures%20%26%20Algorithms/anagram-groups) |
| Top K Frequent Elements | Count with a hash map, keep a min-heap of size k | O(n log k) | O(n) | [code](Data%20Structures%20%26%20Algorithms/top-k-elements-in-list) |
| Product of Array Except Self | Prefix and suffix products in one output array | O(n) | O(1) extra | [code](Data%20Structures%20%26%20Algorithms/products-of-array-discluding-self) |

---

## How the solutions improved

A few problems where the second submission is a real improvement over the first:

- **Top K Frequent Elements:** first sorted all counts, O(n log n). Rewrote it with a min-heap of size k, O(n log k).
- **Product of Array Except Self:** first used separate prefix and suffix arrays, O(n) extra space. Rewrote it to build both passes into the output array, O(1) extra space.
- **Valid Anagram:** cleaned up the counting with `dict.get()` and simplified the lookup check.

---

## Repo structure

Solutions sync automatically from NeetCode when I submit:

```
Data Structures & Algorithms/
  <problem-name>/
    submission-0.py   first attempt
    submission-1.py   next version
```
