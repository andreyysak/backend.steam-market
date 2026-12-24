from abc import ABC, abstractmethod
from typing import Any
import httpx


class BaseProvider(ABC):
  def __init__(self, base_url: str, api_key: str, timeout: float = 10.0) -> None:
    self.base_url = base_url.rstrip('/')
    self.api_key = api_key
    self.client = httpx.AsyncClient(
      base_url=self.base_url,
      timeout=timeout,
      headers={'x-api-key': api_key}
    )
    
  async def close(self) -> None:
    await self.client.aclose()
    
  async def get_json(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
    response = await self.client.get(path, params=params)
    response.raise_for_status()
    return response.json()
  
  @abstractmethod
  async def get_items(self, game_id: str) -> list[dict[str, Any]]:
        """Отримати предмети гри."""

  @abstractmethod
  async def get_prices(
        self,
        game_id: str,
        item_ids: list[str],
    ) -> list[dict[str, Any]]:
        """Отримати актуальні ціни предметів."""