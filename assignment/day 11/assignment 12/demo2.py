import asyncio

async def get_faculty():
    print("Fetching faculty information...")

    await asyncio.sleep(3)

    return ["Amit", "Rahul", "Sneha"]


async def main():
    print("Application is started")

    faculty = await get_faculty()

    print(faculty)

    print("Application is completed")


asyncio.run(main())