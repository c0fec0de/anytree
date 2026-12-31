from anytree import Node
from anytree.util import commonancestors, leftsibling, rightsibling

from .helper import eq_


def test_commonancestors():
    """Commonancestors."""
    udo = Node("Udo")
    marc = Node("Marc", parent=udo)
    lian = Node("Lian", parent=marc)
    dan = Node("Dan", parent=udo)
    jet = Node("Jet", parent=dan)
    joe = Node("Joe", parent=dan)

    eq_(commonancestors(jet, joe), (udo, dan))
    eq_(commonancestors(jet, marc), (udo,))
    eq_(commonancestors(jet), (udo, dan))
    eq_(commonancestors(), ())
    eq_(commonancestors(jet, lian), (udo,))


def test_leftsibling():
    """Leftsibling."""
    dan = Node("Dan")
    jet = Node("Jet", parent=dan)
    jan = Node("Jan", parent=dan)
    joe = Node("Joe", parent=dan)
    eq_(leftsibling(dan), None)
    eq_(leftsibling(jet), None)
    eq_(leftsibling(jan), jet)
    eq_(leftsibling(joe), jan)


def test_rightsibling():
    """Rightsibling."""
    dan = Node("Dan")
    jet = Node("Jet", parent=dan)
    jan = Node("Jan", parent=dan)
    joe = Node("Joe", parent=dan)
    eq_(rightsibling(dan), None)
    eq_(rightsibling(jet), jan)
    eq_(rightsibling(jan), joe)
    eq_(rightsibling(joe), None)


def test_siblings_with_equal_nodes():
    """Distinct nodes with equal names still have their own positions."""

    class NamedNode(Node):
        def __eq__(self, other):
            return isinstance(other, NamedNode) and self.name == other.name

    parent = Node("parent")
    first = NamedNode("same", parent=parent)
    middle = NamedNode("same", parent=parent)
    last = NamedNode("same", parent=parent)

    assert leftsibling(first) is None
    assert rightsibling(first) is middle
    assert leftsibling(middle) is first
    assert rightsibling(middle) is last
    assert leftsibling(last) is middle
    assert rightsibling(last) is None
