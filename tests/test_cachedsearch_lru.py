from unittest.mock import Mock

from anytree import Node, cachedsearch, search


def test_repeat_search():
    root = Node("root")
    child = Node("child", parent=root)
    match = Mock(side_effect=lambda node: node is child)
    assert cachedsearch.find(root, filter_=match) is child
    match.reset_mock()
    assert cachedsearch.find(root, filter_=match) is child
    match.assert_not_called()
    cachedsearch.find.cache_clear()


def test_clear_after_update():
    root = Node("root")
    assert cachedsearch.findall(root) == (root,)
    child = Node("child", parent=root)
    assert search.findall(root) == (root, child)
    cachedsearch.findall.cache_clear()
    assert cachedsearch.findall(root) == (root, child)
    cachedsearch.findall.cache_clear()


def test_unhashable_value():
    root = Node("root", tags=["blue"])
    assert cachedsearch.find_by_attr(root, ["blue"], name="tags") is root
    assert cachedsearch.findall_by_attr(root, value=["blue"], name="tags") == (root,)


def test_bounded_cache():
    root = Node("root")
    for index in range(cachedsearch.CACHE_SIZE + 1):
        assert cachedsearch.find_by_attr(root, index) is None
    assert cachedsearch.find_by_attr.cache_info().currsize == cachedsearch.CACHE_SIZE
    cachedsearch.find_by_attr.cache_clear()


def test_distinct_trees_with_equal_roots():
    class NamedNode(Node):
        def __eq__(self, other):
            return isinstance(other, NamedNode) and self.name == other.name

        def __hash__(self):
            return hash(self.name)

    left = NamedNode("root")
    right = NamedNode("root")
    first = Node("child", parent=left)
    second = Node("child", parent=right)
    assert cachedsearch.find_by_attr(left, "child") is first
    assert cachedsearch.find_by_attr(right, "child") is second
    cachedsearch.find_by_attr.cache_clear()
