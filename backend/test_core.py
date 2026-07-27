import asyncio

from app.core.kyora_core import KyoraCore


async def main():
    core = KyoraCore()

    result = await core.process("Hello Kyora")

    print(result)


asyncio.run(main())