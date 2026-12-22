import random

from swap_nodes_in_pairs import swap_pairs, to_linked_list, to_list


def _brute_force(values):
    result = list(values)
    for i in range(0, len(result) - 1, 2):
        result[i], result[i + 1] = result[i + 1], result[i]
    return result


class TestSwapPairs:
    def test_an_even_length_list(self):
        assert to_list(swap_pairs(to_linked_list([1, 2, 3, 4]))) == [2, 1, 4, 3]

    def test_an_empty_list(self):
        assert to_list(swap_pairs(to_linked_list([]))) == []

    def test_a_single_node_has_no_partner_to_swap_with(self):
        assert to_list(swap_pairs(to_linked_list([1]))) == [1]

    def test_an_odd_length_list_leaves_the_trailing_node_untouched(self):
        assert to_list(swap_pairs(to_linked_list([1, 2, 3]))) == [2, 1, 3]

    def test_the_first_pair_is_swapped_correctly(self):
        """This specifically exercises the dummy-node mechanism:
        swapping the very first pair must correctly become the
        new head of the list, not just swap values in place."""
        result_head = swap_pairs(to_linked_list([1, 2]))
        assert result_head.value == 2
        assert result_head.next.value == 1


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_an_index_swap_reference(self):
        """The core correctness property: the node-relinking
        swap must produce the same sequence of values as a
        straightforward reference that swaps adjacent pairs by
        index in a plain Python list - confirming the dummy-node
        and previous-pointer bookkeeping correctly handles every
        pair, including the first pair and any trailing unpaired
        node, across many random list lengths."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 15)
            values = [rng.randint(0, 50) for _ in range(n)]
            got = to_list(swap_pairs(to_linked_list(values)))
            assert got == _brute_force(values)
