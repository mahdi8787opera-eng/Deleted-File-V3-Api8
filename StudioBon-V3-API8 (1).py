# ba_meta require api 9
from functools import partial
import babase
import bascenev1 as bs

TEXTS = ['U', 'H', 'Sh']
WIDTH = 110   # عرض هر دکمه
HEIGHT = 70   # ارتفاع هر دکمه
GAP = 12      # فاصله‌ی دکمه‌ها

class QuickTab(babase.DevConsoleTab):
    def refresh(self):
        h = min(HEIGHT, self.height - 10)
        for i, text in enumerate(TEXTS):
            self.button(
                text,
                pos=(20 + i * (WIDTH + GAP), self.height - h - 5),
                size=(WIDTH, h),
                h_anchor='left',
                label_scale=1.2,
                call=partial(bs.chatmessage, text),
            )

# ba_meta export babase.Plugin
class QuickTabPlugin(babase.Plugin):
    def on_app_running(self):
                babase.app.devconsole.tabs[:] = [
            babase.DevConsoleTabEntry('Quick', QuickTab)
                ]
