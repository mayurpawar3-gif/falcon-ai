from app.brain.models import (
    EngineResult,
    Recommendation,
)


class MasterBrain:

    def __init__(self):
        self.results: list[EngineResult] = []

    def collect(
        self,
        result: EngineResult
    ) -> None:
        self.results.append(result)

    def decide(self) -> Recommendation:
        """
        Fusion logic will be added later.
        """

        raise NotImplementedError