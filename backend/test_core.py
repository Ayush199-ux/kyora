from pathlib import Path
from dotenv import load_dotenv
import asyncio

load_dotenv(Path(__file__).parent / ".env")

from app.managers.ai.manager import AIManager


async def main():

    manager = AIManager()

    print(manager.available_providers())

    response = await manager.generate(
        "Say hello in one sentence."
    )

    print(response)


asyncio.run(main())