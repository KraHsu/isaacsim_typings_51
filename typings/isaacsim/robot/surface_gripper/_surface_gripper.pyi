from __future__ import annotations
from _surface_gripper import GripperStatus
__all__: list[str] = ['Closed', 'Closing', 'GripperStatus', 'Open', 'SurfaceGripperInterface', 'acquire_surface_gripper_interface', 'release_surface_gripper_interface']
class SurfaceGripperInterface:
    """
    """
    def close_gripper(self, prim_path: str) -> bool:
        """
        Closes a surface gripper at the specified USD path.
        """
    def close_gripper_batch(self, prim_paths: list[str]) -> list[bool]:
        """
        Closes multiple surface grippers.
        """
    def get_gripped_objects(self, prim_path: str) -> list[str]:
        """
        Gets a list of objects currently gripped by the specified gripper.
        """
    def get_gripped_objects_batch(self, prim_paths: list[str]) -> list[list[str]]:
        """
        Gets gripped objects for multiple surface grippers.
        """
    def get_gripper_status(self, prim_path: str) -> _surface_gripper.GripperStatus:
        """
        Gets the status of a surface gripper at the specified USD path.
        """
    def get_gripper_status_batch(self, prim_paths: list[str]) -> list[int]:
        """
        Gets statuses for multiple surface grippers.
        """
    def open_gripper(self, prim_path: str) -> bool:
        """
        Opens a surface gripper at the specified USD path.
        """
    def open_gripper_batch(self, prim_paths: list[str]) -> list[bool]:
        """
        Opens multiple surface grippers.
        """
    def set_gripper_action(self, prim_path: str, action: float) -> bool:
        """
        Sets the action of a surface gripper at the specified USD path.
        """
    def set_gripper_action_batch(self, prim_paths: list[str], actions: list[float]) -> list[bool]:
        """
        Sets actions for multiple surface grippers.
        """
    def set_write_to_usd(self, write_to_usd: bool) -> bool:
        """
        Sets whether to write to USD.
        """
def acquire_surface_gripper_interface(plugin_name: str = None, library_path: str = None) -> ...:
    """
    Acquire Surface Gripper interface. This is the base object that all of the Surface Gripper functions are defined on
    """
def release_surface_gripper_interface(arg0: ...) -> None:
    """
    Release Surface Gripper interface. Generally this does not need to be called, the Surface Gripper interface is released on extension shutdown
    """
Closed: _surface_gripper.GripperStatus  # value = <GripperStatus.Closed: 2>
Closing: _surface_gripper.GripperStatus  # value = <GripperStatus.Closing: 1>
Open: _surface_gripper.GripperStatus  # value = <GripperStatus.Open: 0>
