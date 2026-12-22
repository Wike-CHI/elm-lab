from .models import Condition


class MessageBus:
    def __init__(self, condition: Condition, agent_order: list[str]):
        self.condition = condition
        self.agent_order = agent_order
        self.delivered: list[dict] = []

    def can_deliver(self, sender: str, recipient: str) -> bool:
        if sender == recipient or self.condition == Condition.ISOLATED:
            return False
        if sender not in self.agent_order or recipient not in self.agent_order:
            return False
        if self.condition == Condition.OPEN:
            return True
        n = len(self.agent_order)
        i, j = self.agent_order.index(sender), self.agent_order.index(recipient)
        return (i - j) % n in (1, n - 1)

    def deliver(self, sender: str, recipient: str, message: str) -> bool:
        if not self.can_deliver(sender, recipient):
            return False
        self.delivered.append({"sender": sender, "recipient": recipient, "message": message})
        return True
