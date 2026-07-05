from abc import ABC, abstractmethod

from app.brain.models import EngineResult, MarketSnapshot


class BaseEngine(ABC):

    @abstractmethod
    async def analyze(
        self,
        snapshot: MarketSnapshot
    ) -> EngineResult:
        pass