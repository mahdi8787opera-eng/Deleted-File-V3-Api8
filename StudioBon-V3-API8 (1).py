# ba_meta require api 9
from functools import partial
import babase
import bascenev1 as bs

X, Y = 5, 10      # جای دکمه‌ها
W, H = 45, 25     # اندازه‌ی دکمه‌ها

def wrap(factory):
    def make():
        tab = factory()
        original = tab.refresh
        def refresh():
            original()
            for i, text in enumerate(['U', 'H', 'Sh']):
                tab.button(
                    text,
                    pos=(X, Y + (2 - i) * (H + 5)),
                    size=(W, H),
                    h_anchor='left',
                    label_scale=0.6,
                    call=partial(bs.chatmessage, text),
                )
        tab.refresh = refresh
        return tab
    return make

def install():
    for entry in babase.app.devconsole.tabs:
        entry.factory = wrap(entry.factory)

# ba_meta export babase.Plugin
class DevQuickButtons(babase.Plugin):
    def on_app_running(self):
        babase.apptimer(1.0, install)
