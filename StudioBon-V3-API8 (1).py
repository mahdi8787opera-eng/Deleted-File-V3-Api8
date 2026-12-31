# ba_meta require api 9
from functools import partial
import babase
import bascenev1 as bs

TEXTS = ['سلام', 'gg', 'کمک!']

class ChatTab(babase.DevConsoleTab):
    def refresh(self):
        for i, text in enumerate(TEXTS):
            self.button(
                text,
                pos=(-200 + i * 140, 20),
                size=(130, 45),
                h_anchor='center',
                call=partial(bs.chatmessage, text),
            )

# ba_meta export babase.Plugin
class DevChat(babase.Plugin):
    def on_app_running(self):
        babase.app.devconsole.tabs.append(
            babase.DevConsoleTabEntry('Chat', ChatTab)
        )
