from __future__ import annotations
from omni import ui
import omni.ui.color_utils
__all__: list[str] = ['CONTEXT_MENU_STYLE', 'THUMBNAIL_STYLE', 'cl', 'ui']
CONTEXT_MENU_STYLE: dict  # value = {'Menu': {'background_color': 'context_menu_background_color', 'color': 'context_menu_text', 'border_radius': 2}, 'Menu.Item': {'background_color': 0, 'margin': 0}, 'Separator': {'background_color': 0, 'color': 'context_menu_separator'}}
THUMBNAIL_STYLE: dict = {'GridView.Item:selected': {'background_color': 1157627903, 'color': 4278237558}}
cl: omni.ui.color_utils.ColorShade  # value = <omni.ui.color_utils.ColorShade object>
