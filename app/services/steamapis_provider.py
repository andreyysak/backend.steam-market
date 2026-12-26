from typing import Any

from app.services.base_provider import BaseProvider


class SteamApisProvider(BaseProvider):
    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.steamapis.com",
        timeout: float = 15.0,
    ) -> None:
        super().__init__(base_url=base_url, api_key=api_key, timeout=timeout)

    async def get_items(self, game_id: str) -> list[dict[str, Any]]:
        data = await self.get_json(f"/v2/market/items/{game_id}")
        if isinstance(data, list):
            return data
        return data.get("data", [])

    async def get_prices(
        self,
        game_id: str,
        item_ids: list[str],
    ) -> list[dict[str, Any]]:
        raise NotImplementedError("Буде реалізовано на етапі 2.4")
