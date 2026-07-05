from app.brain.models import MarketSnapshot


class MarketBus:
    """
    Holds the latest synchronized market snapshot.
    """

    def __init__(self):
        self._snapshot: MarketSnapshot | None = None

    def publish(self, snapshot: MarketSnapshot) -> None:
        self._snapshot = snapshot

    def latest(self) -> MarketSnapshot | None:
        return self._snapshot
        