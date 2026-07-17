"""Read the latest inbox messages via Microsoft Graph and print them."""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mailpilot.services.container import build_container


async def main() -> None:
    container = build_container()
    messages = await container.mail.list_inbox_messages(limit=5)

    if not messages:
        print("Keine Mails im Posteingang gefunden.")
        return

    print(f"{len(messages)} neueste Mail(s) im Posteingang:\n")
    for index, email in enumerate(messages, start=1):
        print(f"--- Mail {index} ---")
        print(f"Von:     {email.sender}")
        print(f"Betreff: {email.subject}")
        print(f"Inhalt:  {email.body[:200]}{'...' if len(email.body) > 200 else ''}")
        print()


if __name__ == "__main__":
    asyncio.run(main())
