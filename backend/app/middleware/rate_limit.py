import time
from collections import defaultdict, deque

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse


class InMemoryRateLimiterMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, max_requests_per_minute: int = 120):
        super().__init__(app)
        self.max_requests = max_requests_per_minute
        self.hits: dict[str, deque[float]] = defaultdict(deque)

    async def dispatch(self, request, call_next):
        client = request.client.host if request.client else "unknown"
        now = time.time()
        window = now - 60
        q = self.hits[client]
        while q and q[0] < window:
            q.popleft()
        if len(q) >= self.max_requests:
            return JSONResponse(status_code=429, content={"detail": "rate limit exceeded"})
        q.append(now)
        return await call_next(request)
