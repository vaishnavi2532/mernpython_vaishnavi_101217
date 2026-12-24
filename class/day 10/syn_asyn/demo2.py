import asyncio
async def display_message():
    print("display message...")

    await asyncio.sleep(3)

    print("message displayed...")

async def main():
        print("before display message ")

        task = display_message()

        print("after display message")

        await task

asyncio.run(main())
        