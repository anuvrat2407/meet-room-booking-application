from redis import Redis


def init_redis() -> Redis:
    return Redis(host="localhost", port=6379, db=0, decode_responses=True)


def close_redis(redis_client: Redis):
    redis_client.close()
