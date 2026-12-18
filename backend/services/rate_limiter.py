import time
from collections import defaultdict, deque
from fastapi import HTTPException, Request

MAX_REQUESTS = 5
TIME_WINDOW = 60

request_records = defaultdict(deque)


def check_rate_limit(author: str):
    current_time = time.time()

    requests = request_records[author]

    while requests and current_time - requests[0] >= TIME_WINDOW:
        requests.popleft()

    if len(requests) >= MAX_REQUESTS:
        retry_after = int(TIME_WINDOW - (current_time - requests[0]))

        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Try again later.",
            headers={"Retry-After": str(max(1, retry_after))}
        )

    requests.append(current_time)
