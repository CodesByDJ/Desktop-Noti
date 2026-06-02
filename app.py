import asyncio
from statistics import NormalDist

from desktop_notifier import DesktopNotifier, Urgency, Button , DEFAULT_SOUND


notifier = DesktopNotifier(app_name="Assistants")

tousermessage = "Fix your life buddy"
tousertitle = "Virtual Assistant"
notiDuration = 1000
isRunning = True
normalTimeout = 14400
sleepDuration = normalTimeout
napDuration = 30

async def main():
    global sleepDuration

    while isRunning:
        await toUserPromt()
        await asyncio.sleep(sleepDuration)
        sleepDuration = normalTimeout
   #current problme is sleepduration getc changed on
   # more time button press but changes so fast back that it
   # doesnt actually change the time. fix sleepfuration so 
   # onpressed changes time and sticks. look up events      



async def toUserPromt():
        await notifier.send(
                title=tousertitle, 
                message=tousermessage,
                urgency=Urgency.Critical,
                buttons=[
                    Button(
                        title = "Mark as Read",
                       on_pressed = lambda: print("Marked as Read")
                    ),
                    Button(
                        title = "Give me More time",
                        on_pressed = timeChanger
                    )
                ],
                sound=DEFAULT_SOUND,
                timeout= notiDuration,
                )

def timeChanger():
    global sleepDuration
    sleepDuration = napDuration

#def setIsRunning():
 #   global isRunning
  #  isRunning = False


asyncio.run(main())


