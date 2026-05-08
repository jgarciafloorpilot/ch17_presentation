import asyncio

async def fetch_user():
    await asyncio.sleep(1)
    return {"id": 1, "name": "Mario"}


async def fetch_orders():
    await asyncio.sleep(1)
    return ["order-1", "order-2"]

async def fetch_notifications():
    await asyncio.sleep(1)
    return 5

async def main():
    user, orders, notifications = await asyncio.gather(
        fetch_user(),
        fetch_orders(),
        fetch_notifications(),
    )
    print(user)
    print(orders)
    print(notifications)

asyncio.run(main())