# ba_meta require api 9
from functools import partial
import babase
import bauiv1 as bui
import bascenev1 as bs

TEXTS = ['سلام', 'gg', 'کمک!']

# ba_meta export babase.Plugin
class QuickChat(babase.Plugin):
    def on_app_running(self):
        self.root = None
        self.timer = babase.AppTimer(1.0, self.draw, repeat=True)

    def draw(self):
        if self.root and self.root.exists():
            return
        self.root = bui.containerwidget(
            parent=bui.get_special_widget('overlay_stack'),
            size=(0, 0),
            background=False,
            stack_offset=(-500, 100),  # جای دکمه‌ها (x, y)
        )
        for i, text in enumerate(TEXTS):
            bui.buttonwidget(
                parent=self.root,
                position=(0, -i * 55),
                size=(100, 45),
                label=text,
                selectable=False,
                on_activate_call=partial(bs.chatmessage, text),
            )
