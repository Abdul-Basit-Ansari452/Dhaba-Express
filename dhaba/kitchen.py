"""Pay, cook and deliver many orders at the same time."""

import asyncio
import logging

import httpx2

from dhaba import config
from dhaba.decorators import async_timer
from dhaba.errors import PaymentFailed
from dhaba.models import Dish, Order
from dhaba.orders import get_menu, orders_with_status, set_status
from dhaba.services import delivery_minutes, take_payment

logger = logging.getLogger(__name__)


async def process_order(order: Order, dish: Dish, stoves: asyncio.Semaphore) -> None:
    """Take one order from placed to delivered, or to failed."""
    try:
        await take_payment(order)
    except PaymentFailed:
        logger.exception("Payment failed for order %s", order.id)
        set_status(order, "failed")
        return
    set_status(order, "paid")
    async with stoves:
        await asyncio.sleep(dish.cook_seconds)
        set_status(order, "cooked")
    await asyncio.sleep(0.2)
    set_status(order, "delivered")


@async_timer
async def process_all() -> tuple[list[Order], int]:
    """Process every waiting order. Return the orders and delivery time."""
    if config.STOVES < 1:
        raise ValueError("STOVES must be at least 1")
    waiting = orders_with_status("placed")
    menu = get_menu()
    stoves = asyncio.Semaphore(config.STOVES)
    async with httpx2.AsyncClient(timeout=5) as client, asyncio.TaskGroup() as group:
        minutes_task = group.create_task(delivery_minutes(client))
        for order in waiting:
            group.create_task(process_order(order, menu[order.dish], stoves))
    return waiting, minutes_task.result()
