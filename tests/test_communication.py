from eim.communication import MessageBus
from eim.models import Condition


def test_isolated_blocks_messages():
    bus = MessageBus(Condition.ISOLATED, ["a", "b", "c", "d"])
    assert not bus.can_deliver("a", "b")


def test_ring_allows_neighbors_not_opposite():
    bus = MessageBus(Condition.RING, ["a", "b", "c", "d"])
    assert bus.can_deliver("a", "b")
    assert bus.can_deliver("a", "d")
    assert not bus.can_deliver("a", "c")
