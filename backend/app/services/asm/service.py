from typing import Any


async def scan_domain(domain: str, org_id: str) -> dict[str, Any]:
    return {
        "org_id": org_id,
        "domain": domain,
        "subdomains": [f"api.{domain}", f"portal.{domain}"],
        "assets": [{"host": f"api.{domain}", "service": "https", "exposure": "internet"}],
        "status": "queued",
        "mode": "safe-read-only",
    }
