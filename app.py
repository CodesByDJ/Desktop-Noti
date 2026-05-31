import asyncio
from desktop_notifier import DesktopNotifier, Urgency, Button , DEFAULT_SOUND

notifier = DesktopNotifier(app_name="Assistants")

tousermessage = str("Fix your life buddy")
tousertitle = str("Virtual Assistant")
notiDuration = int("1000")

async def main():
    await toUserPromt()



async def toUserPromt():
        await notifier.send(
                title=tousertitle, 
                message=tousermessage,
                urgency=Urgency.Critical,
                buttons=[
                    Button(
                        title = "Mark as Read",
                        on_pressed = lambda: print("Marked as Read"),
                    ),
                    Button(
                        title = "Give me More time",
                        on_pressed = lambda: print("More time given"),
                    )
                ],
                sound=DEFAULT_SOUND,
                timeout= notiDuration,
                )

asyncio.run(main())

