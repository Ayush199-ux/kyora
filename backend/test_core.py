import asyncio
from pathlib import Path

from app.managers.session.manager import SessionManager
from app.core.request_context import RequestContext
from app.models.request_session import RequestSession

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent / ".env")
from app.core.kyora_core import KyoraCore


async def main():
    core = KyoraCore()
    session_manager = SessionManager()

    print("=" * 60)
    print("KYORA TEST")
    print("=" * 60)

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in {"exit", "quit"}:
            break


        session = session_manager.get_session("default")

        request = RequestSession(
            request_id="pending"
        )

        context = RequestContext(
            session=session,
            request=request,
            user_input=user_input,
        )

        result = await core.process(context)

        print("\nKyora:")
        print(result.output)
        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())







