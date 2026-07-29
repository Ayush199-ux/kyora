from pathlib import Path
from dotenv import load_dotenv
import asyncio

load_dotenv(Path(__file__).parent / ".env")

from app.core.kyora_core import KyoraCore


async def main():

    core = KyoraCore()

    result = await core.process("Hello Kyora")

    print(result)


asyncio.run(main())