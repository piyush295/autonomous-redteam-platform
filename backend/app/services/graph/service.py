from typing import Any

from neo4j import AsyncGraphDatabase

from app.core.config import get_settings


class GraphQueries:
    BLAST_RADIUS = """
        MATCH (a:Asset {id: $asset_id})-[:TRUSTS|PRIV_ESC*1..4]->(n)
        RETURN labels(n) AS labels, n.id AS id
    """

    SHORTEST_PATH = """
        MATCH (src:Asset {id: $source_asset_id}), (dst:Asset {id: $target_asset_id})
        MATCH p = shortestPath((src)-[:TRUSTS|PRIV_ESC*..6]->(dst))
        RETURN [n IN nodes(p) | n.id] AS node_path, length(p) AS hop_count
    """


class GraphService:
    def __init__(self):
        settings = get_settings()
        self.driver = AsyncGraphDatabase.driver(settings.neo4j_uri, auth=(settings.neo4j_user, settings.neo4j_password))

    async def blast_radius(self, asset_id: str) -> list[dict[str, Any]]:
        async with self.driver.session() as session:
            result = await session.run(GraphQueries.BLAST_RADIUS, asset_id=asset_id)
            nodes = [record.data() async for record in result]
            for node in nodes:
                node["relationship_score"] = 0.6
            return nodes

    async def shortest_path(self, source_asset_id: str, target_asset_id: str) -> dict[str, Any]:
        async with self.driver.session() as session:
            result = await session.run(
                GraphQueries.SHORTEST_PATH,
                source_asset_id=source_asset_id,
                target_asset_id=target_asset_id,
            )
            record = await result.single()
            if not record:
                return {"node_path": [], "hop_count": None, "risk": "none"}
            hop_count = record["hop_count"]
            return {"node_path": record["node_path"], "hop_count": hop_count, "risk": "high" if hop_count <= 3 else "medium"}
