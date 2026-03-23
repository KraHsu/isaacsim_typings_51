from __future__ import annotations
import carb as carb
from isaacsim.core.utils.stage import get_next_free_path
from isaacsim.core.utils.xforms import reset_and_set_xform_ops
import omni as omni
from omni.isaac import IsaacSensorSchema
from omni.isaac import RangeSensorSchema
import pxr.Gf
from pxr import Gf
from pxr import UsdGeom
import typing
__all__: list[str] = ['Gf', 'IsaacSensorCreateLightBeamSensor', 'IsaacSensorSchema', 'RangeSensorCreateGeneric', 'RangeSensorCreateLidar', 'RangeSensorCreatePrim', 'RangeSensorSchema', 'UsdGeom', 'carb', 'get_next_free_path', 'omni', 'reset_and_set_xform_ops', 'setup_base_prim']
class IsaacSensorCreateLightBeamSensor(omni.kit.commands.command.Command):
    """
    Command class to create a light beam sensor.
    
        Args:
            path: Path for the new prim.
            parent: Parent prim path.
            translation: Translation vector for the prim.
            orientation: Orientation quaternion for the prim.
            num_rays: Number of rays for the light beam sensor.
            curtain_length: Length of the curtain for multi-ray sensors.
            forward_axis: Forward direction axis.
            curtain_axis: Curtain direction axis.
            min_range: Minimum range of the sensor.
            max_range: Maximum range of the sensor.
            draw_points: Whether to draw points for visualization.
            draw_lines: Whether to draw lines for visualization.
            **kwargs: Additional keyword arguments.
        
    """
    __abstractmethods__: typing.ClassVar[frozenset]  # value = frozenset()
    _abc_impl: typing.ClassVar[_abc._abc_data]  # value = <_abc._abc_data object>
    def __init__(self, path: str = '/LightBeam_Sensor', parent: str = None, translation: pxr.Gf.Vec3d = ..., orientation: pxr.Gf.Quatd = ..., num_rays: int = 1, curtain_length: float = 0.0, forward_axis: pxr.Gf.Vec3d = ..., curtain_axis: pxr.Gf.Vec3d = ..., min_range: float = 0.4, max_range: float = 100.0, draw_points: bool = False, draw_lines: bool = False, **kwargs):
        ...
    def do(self):
        """
        Execute the command to create the light beam sensor.
        
                Returns:
                    The created USD prim, or None if creation failed.
                
        """
    def undo(self):
        """
        Undo the command by removing the created prim.
        
                Returns:
                    Result of the undo operation.
                
        """
class RangeSensorCreateGeneric(omni.kit.commands.command.Command):
    """
    Command class to create a generic range sensor.
    
        Typical usage example:
    
        .. code-block:: python
    
            result, prim = omni.kit.commands.execute(
                "RangeSensorCreateGeneric",
                path="/GenericSensor",
                parent=None,
                translation=Gf.Vec3d(0, 0, 0),
                orientation=Gf.Quatd(1, 0, 0, 0),
                min_range=0.4,
                max_range=100.0,
                draw_points=False,
                draw_lines=False,
                sampling_rate=60,
            )
        
    """
    __abstractmethods__: typing.ClassVar[frozenset]  # value = frozenset()
    _abc_impl: typing.ClassVar[_abc._abc_data]  # value = <_abc._abc_data object>
    def __init__(self, path: str = '/GenericSensor', parent = None, translation: pxr.Gf.Vec3d = ..., orientation: pxr.Gf.Quatd = ..., min_range: float = 0.4, max_range: float = 100.0, draw_points: bool = False, draw_lines: bool = False, sampling_rate: int = 60):
        ...
    def do(self):
        """
        Execute the command to create the generic range sensor.
        
                Returns:
                    The created USD prim, or None if creation failed.
                
        """
    def undo(self):
        """
        Undo the command by removing the created prim.
        
                Returns:
                    Result of the undo operation.
                
        """
class RangeSensorCreateLidar(omni.kit.commands.command.Command):
    """
    Command class to create a lidar sensor.
    
        Typical usage example:
    
        .. code-block:: python
    
            result, prim = omni.kit.commands.execute(
                "RangeSensorCreateLidar",
                path="/Lidar",
                parent=None,
                translation=Gf.Vec3d(0, 0, 0),
                orientation=Gf.Quatd(1, 0, 0, 0),
                min_range=0.4,
                max_range=100.0,
                draw_points=False,
                draw_lines=False,
                horizontal_fov=360.0,
                vertical_fov=30.0,
                horizontal_resolution=0.4,
                vertical_resolution=4.0,
                rotation_rate=20.0,
                high_lod=False,
                yaw_offset=0.0,
                enable_semantics=False,
            )
        
    """
    __abstractmethods__: typing.ClassVar[frozenset]  # value = frozenset()
    _abc_impl: typing.ClassVar[_abc._abc_data]  # value = <_abc._abc_data object>
    def __init__(self, path: str = '/Lidar', parent = None, translation: pxr.Gf.Vec3d = ..., orientation: pxr.Gf.Quatd = ..., min_range: float = 0.4, max_range: float = 100.0, draw_points: bool = False, draw_lines: bool = False, horizontal_fov: float = 360.0, vertical_fov: float = 30.0, horizontal_resolution: float = 0.4, vertical_resolution: float = 4.0, rotation_rate: float = 20.0, high_lod: bool = False, yaw_offset: float = 0.0, enable_semantics: bool = False):
        ...
    def do(self):
        """
        Execute the command to create the lidar sensor.
        
                Returns:
                    The created USD prim, or None if creation failed.
                
        """
    def undo(self):
        """
        Undo the command by removing the created prim.
        
                Returns:
                    Result of the undo operation.
                
        """
class RangeSensorCreatePrim(omni.kit.commands.command.Command):
    """
    Base command for creating range sensor prims.
    
        This command is used to create each range sensor prim and handles undo operations
        so that individual prim commands don't have to implement their own undo logic.
    
        Args:
            path: Path for the new prim.
            parent: Parent prim path.
            schema_type: Schema type to use for the prim.
            translation: Translation vector for the prim.
            orientation: Orientation quaternion for the prim.
            visibility: Whether the prim is visible.
            min_range: Minimum range of the sensor.
            max_range: Maximum range of the sensor.
            draw_points: Whether to draw points for visualization.
            draw_lines: Whether to draw lines for visualization.
        
    """
    __abstractmethods__: typing.ClassVar[frozenset]  # value = frozenset()
    _abc_impl: typing.ClassVar[_abc._abc_data]  # value = <_abc._abc_data object>
    def __init__(self, path: str = '', parent: str = '', schema_type = omni.isaac.RangeSensorSchema.Lidar, translation: typing.Optional[pxr.Gf.Vec3d] = ..., orientation: typing.Optional[pxr.Gf.Quatd] = ..., visibility: typing.Optional[bool] = False, min_range: typing.Optional[float] = 0.4, max_range: typing.Optional[float] = 100.0, draw_points: typing.Optional[bool] = False, draw_lines: typing.Optional[bool] = False):
        ...
    def do(self):
        """
        Execute the command to create the range sensor prim.
        
                Returns:
                    The created USD prim.
                
        """
    def undo(self):
        """
        Undo the command by removing the created prim.
        
                Returns:
                    Result of the undo operation.
                
        """
def setup_base_prim(prim, schema_type, enabled, draw_points, draw_lines, min_range, max_range):
    """
    Set up base attributes for a range sensor prim.
    
        Args:
            prim: The USD prim to set up.
            schema_type: The schema type class to use for attribute creation.
            enabled: Whether the sensor is enabled.
            draw_points: Whether to draw points for visualization.
            draw_lines: Whether to draw lines for visualization.
            min_range: Minimum range of the sensor.
            max_range: Maximum range of the sensor.
        
    """
