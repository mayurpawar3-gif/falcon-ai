from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """
    Every external data source must implement this interface.
    """

    @abstractmethod
    async def fetch(self):
        """Fetch raw data from an external source."""
        raise NotImplementedError