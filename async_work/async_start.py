import asyncio
import time


async def cook(dish, sec):
    print(f"Cooking {dish}")

    await asyncio.sleep(sec)

    print(f"Done cooking {dish}")
    return dish


async def main():
    start_time = time.perf_counter()

    # Запускаємо приготування трьох страв паралельно
    result = await asyncio.gather(
        cook(dish="soup", sec=3),
        cook(dish="tea", sec=1),
        cook(dish="salad", sec=2),
    )

    timer = time.perf_counter() - start_time

    print(f"All done: {result}")
    print(f"Total time: {timer:.2f} seconds")


asyncio.run(main())