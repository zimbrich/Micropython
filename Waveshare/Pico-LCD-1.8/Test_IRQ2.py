import asyncio
import board
import keypad
async def catch_pin_transitions(pin):
   """Detect pin state changes."""
   with keypad.Keys((pin,), value_when_pressed=False) as keys:
       while True:
           event = keys.events.get()
           if event:
               if event.pressed:
                   print("Pin went low")
               elif event.released:
                   print("Pin went high")
           await asyncio.sleep(0)
async def main():
   interrupt_task = asyncio.create_task(catch_pin_transitions(board.D3))
   await asyncio.gather(interrupt_task)
asyncio.run(main())