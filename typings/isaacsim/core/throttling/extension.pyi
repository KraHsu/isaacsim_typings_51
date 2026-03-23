from __future__ import annotations
import carb as carb
import omni as omni
__all__: list[str] = ['ASYNC_TOGGLE_SETTING', 'Extension', 'MANUAL_TOGGLE_SETTING', 'carb', 'omni']
class Extension(omni.ext._extensions.IExt):
    def _on_frame_update(self, event: carb.events._events.IEvent):
        """
        Frame update callback for async toggle frame delay.
        """
    def _set_loop_manual_mode(self, manual_mode: bool):
        ...
    def _start_frame_counting(self):
        """
        Start counting frames for async rendering delay.
        """
    def on_shutdown(self):
        ...
    def on_startup(self, ext_id):
        ...
    def on_stop_play(self, event: carb.events._events.IEvent):
        ...
ASYNC_TOGGLE_SETTING: str = '/exts/isaacsim.core.throttling/enable_async'
MANUAL_TOGGLE_SETTING: str = '/exts/isaacsim.core.throttling/enable_manualmode'
