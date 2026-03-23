from __future__ import annotations
from omni import ui
import pathlib
from pathlib import Path
__all__: list[str] = ['CURRENT_PATH', 'ICON_COMMON_PATH', 'ICON_PATH', 'Path', 'THEME', 'get_style', 'ui']
def get_style():
    ...
CURRENT_PATH: pathlib.PosixPath  # value = PosixPath('/home/charles/workspace/isaac-sim-5.1.0/extscache/omni.kit.window.content_browser-3.1.3+69cbf6ad/omni/kit/window/content_browser')
ICON_COMMON_PATH: pathlib.PosixPath  # value = PosixPath('/home/charles/workspace/isaac-sim-5.1.0/extscache/omni.kit.window.content_browser-3.1.3+69cbf6ad/icons/common')
ICON_PATH: pathlib.PosixPath  # value = PosixPath('/home/charles/workspace/isaac-sim-5.1.0/extscache/omni.kit.window.content_browser-3.1.3+69cbf6ad/icons/NvidiaDark')
THEME: str = 'NvidiaDark'
