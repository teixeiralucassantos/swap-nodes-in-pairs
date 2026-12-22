# swap-nodes-in-pairs

Swapping every adjacent pair of nodes in a singly linked list,
built entirely from scratch by relinking the nodes themselves
(not just copying their values).

## Decisions worth knowing

- **A dummy node before the real head lets the very first pair be
  swapped with the exact same logic as every other pair** - without
  it, swapping the first two nodes would need to update an
  external `head` variable instead of some earlier node's `next`
  pointer, a genuinely different operation from every other swap
  in the list. `test_the_first_pair_is_swapped_correctly` checks
  this specifically.
- **`previous` always points to the node immediately before the
  pair currently being swapped**, and is advanced to the second
  node of that pair (now in the first position after swapping)
  once the relink is done - correctly set up to process the next
  pair in the same way.
- **A trailing single node (odd-length list) is left untouched**,
  since the loop's condition (`previous.next.next is not None`)
  naturally stops before trying to pair it with anything.
- **Nodes are actually relinked, not just their values swapped** -
  a point worth noting because swapping values would also solve
  this specific problem, but relinking is the more general
  technique (and the one actually asked for in the classic
  formulation of this problem, since the values might not even be
  comparable or copyable in a more general node type).

## Usage

```python
from swap_nodes_in_pairs import swap_pairs, to_linked_list, to_list

to_list(swap_pairs(to_linked_list([1, 2, 3, 4])))  # [2, 1, 4, 3]
to_list(swap_pairs(to_linked_list([1, 2, 3])))     # [2, 1, 3]
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a card-dealing pairwise-
swap scenario, the first-pair-becomes-new-head case, degenerate
cases, and 150 random lists matched against an independent index-
based swap reference.

- `test_many_random_lists_match_an_index_swap_reference` is the
  strongest available correctness check - confirming the dummy-
  node and previous-pointer bookkeeping correctly handles every
  pair, including the first pair and any trailing unpaired node,
  across many random list lengths.

## Known limitations

- Mutates the original list's node `next` pointers in place rather
  than building a new list; a caller needing to preserve the
  original list structure must build a fresh copy first, as the
  test suite and demo do via `to_linked_list`.
- Only swaps in groups of exactly two; a caller wanting a general
  k-group swap (or reversal) would need a different function -
  this project's own sibling, `reverse-linked-list-k-group`, solves
  that more general problem but is intentionally kept separate,
  since it is a distinct, self-contained project.
