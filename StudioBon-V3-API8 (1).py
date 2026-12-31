# ba_meta require api 9
from functools import partial
import babase
import bascenev1 as bs

others = []

def toggle(tab):
    tabs = babase.app.devconsole.tabs
    if len(tabs) > 1:
        others[:] = [t for t in tabs if t.name != 'Quick']
        tabs[:] = [t for t in tabs if t.name == 'Quick']
    else:
        tabs.extend(others)
    babase.pushcall(tab.request_refresh)

class QuickTab(babase.DevConsoleTab):
    def refresh(self):
        h = min(70, self.height - 10)
        y = self.height - h - 5
        for i, text in enumerate(['U', 'H', 'Sh']):
            self.button(
                text, pos=(20 + i * 122, y), size=(110, h),
                h_anchor='left', label_scale=1.2,
                call=partial(bs.chatmessage, text),
            )
        more = len(babase.app.devconsole.tabs) == 1
        self.button(
            '+' if more else '-', pos=(386, y), size=(50, h),
            h_anchor='left', call=partial(toggle, self),
        )

def install():
    tabs = babase.app.devconsole.tabs
    others[:] = list(tabs)
    tabs[:] = [babase.DevConsoleTabEntry('Quick', QuickTab)]

# ba_meta export babase.Plugin
class QuickTabPlugin(babase.Plugin):
    def on_app_running(self):
        babase.apptimer(1.0, install)
