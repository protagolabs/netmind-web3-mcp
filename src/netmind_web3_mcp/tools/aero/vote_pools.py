"""Aero vote pool query tools using backend API."""

import httpx

from .config import get_config


VOTE_POOL_SORT_FIELDS = ("vapr", "fees", "incentives", "total_rewards")
VOTE_POOL_FILTER_FIELDS = ("all_pools", "most_rewarded", "least_rewarded")
SUPPORTED_CHAIN_IDS = ("8453",)
DEFAULT_CHAIN_ID = "8453"
DEFAULT_VOTE_POOL_SORT_BY = "vapr"
DEFAULT_VOTE_POOL_FILTER = "most_rewarded"
DEFAULT_VOTE_POOL_LIMIT = 10
DEFAULT_VOTE_POOL_OFFSET = 0
MAX_VOTE_POOL_BATCH_SIZE = 100


async def query_aero_vote_pools(
    q: str | None = None,
    chain_id: str = DEFAULT_CHAIN_ID,
    sort_by: str = DEFAULT_VOTE_POOL_SORT_BY,
    pool_filter: str = DEFAULT_VOTE_POOL_FILTER,
    limit: int = DEFAULT_VOTE_POOL_LIMIT,
    offset: int = DEFAULT_VOTE_POOL_OFFSET,
) -> str:
    """List Aero vote pools.

    Calls GET /api/vote-pools and returns the raw JSON response from the backend.

    Args:
        q: Optional search by LP address or pool token symbol.
        chain_id: Chain ID. Currently only "8453" (Base) is configured by the Aero service.
        sort_by: Sort field. One of: vapr, fees, incentives, total_rewards.
        pool_filter: Pool filter. One of: all_pools, most_rewarded, least_rewarded.
        limit: Page size from 1 to 100.
        offset: Pagination offset, must be 0 or greater.

    Returns:
        Vote pools response in JSON format.
    """
    if chain_id not in SUPPORTED_CHAIN_IDS:
        raise ValueError(f"chain_id must be one of: {', '.join(SUPPORTED_CHAIN_IDS)}")
    if sort_by not in VOTE_POOL_SORT_FIELDS:
        raise ValueError(f"sort_by must be one of: {', '.join(VOTE_POOL_SORT_FIELDS)}")
    if pool_filter not in VOTE_POOL_FILTER_FIELDS:
        raise ValueError(f"pool_filter must be one of: {', '.join(VOTE_POOL_FILTER_FIELDS)}")
    if limit < 1 or limit > MAX_VOTE_POOL_BATCH_SIZE:
        raise ValueError("limit must be between 1 and 100")
    if offset < 0:
        raise ValueError("offset must be 0 or greater")

    config = get_config()
    base_url = config.get_base_url()
    url = f"{base_url}/api/vote-pools"

    params = {
        "chain_id": chain_id,
        "sort_by": sort_by,
        "pool_filter": pool_filter,
        "limit": limit,
        "offset": offset,
    }
    if q and q.strip():
        params["q"] = q.strip()

    response = httpx.get(url, params=params, timeout=config.get_timeout())
    response.raise_for_status()
    return response.text
