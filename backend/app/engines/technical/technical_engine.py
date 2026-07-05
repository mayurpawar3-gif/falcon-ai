from app.brain.models import EngineResult, MarketSnapshot
from app.engines.base_engine import BaseEngine


class TechnicalEngine(BaseEngine):

    async def analyze(
        self,
        snapshot: MarketSnapshot,
    ) -> EngineResult:

        return EngineResult(
            engine="technical",
            score=0,
            confidence=0,
            signals=[],
            warnings=[],
            metadata={},
        )