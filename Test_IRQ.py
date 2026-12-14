import board
import time
import digitalio
import countio

async def catch_interrupt(pin):
  """Detect and handle pin transitions."""
  with countio.Counter(pin) as interrupt:
    while True:
      if interrupt.count > 0:
        interrupt.count = 0
        print("Interrupt detected!")
      await asyncio.sleep(0) # Allow other tasks to run

async def main():
  interrupt_task = asyncio.create_task(catch_interrupt(board.GP2))
  await asyncio.gather(interrupt_task)

asyncio.run(main())