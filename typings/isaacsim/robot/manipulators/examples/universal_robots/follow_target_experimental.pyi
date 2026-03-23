from __future__ import annotations
from isaacsim.core.experimental.materials.impl.visual_materials.preview_surface import PreviewSurfaceMaterial
from isaacsim.core.experimental.objects.impl.shapes.cube import Cube
from isaacsim.core.experimental.prims.impl.geom_prim import GeomPrim
from isaacsim.core.experimental.utils import stage as stage_utils
from isaacsim.robot.manipulators.examples.universal_robots.ur10_experimental import UR10Experimental
from isaacsim.storage.native.nucleus import get_assets_root_path
import numpy as np
import numpy
__all__: list[str] = ['Cube', 'GeomPrim', 'PreviewSurfaceMaterial', 'UR10Experimental', 'UR10FollowTarget', 'get_assets_root_path', 'np', 'stage_utils']
class UR10FollowTarget:
    """
    Standalone UR10 follow target task.
    
        This class provides a complete follow target implementation for UR10 robot
        without inheriting from any base classes. It manages the robot, target cube, and
        provides the necessary interface for the simulation.
    
        Args:
            name (str, optional): Task name. Defaults to "ur10_follow_target".
            target_position (Optional[np.ndarray], optional): Target position [x, y, z]. Defaults to None.
        
    """
    def __init__(self) -> None:
        """
        Initialize the UR follow target task.
        """
    def get_robot_end_effector_position(self) -> numpy.ndarray:
        """
        Get the current robot end effector position.
        
                Returns:
                    Current end effector position [x, y, z].
                
        """
    def get_target_position(self) -> numpy.ndarray:
        """
        Get the current target cube position.
        
                Returns:
                    Current target position [x, y, z].
                
        """
    def move_to_target(self, ik_method: str = 'damped-least-squares') -> None:
        """
        Move the robot end effector towards the target position.
        
                Args:
                    ik_method: The inverse kinematics method to use.
                
        """
    def reset_robot(self) -> None:
        """
        Reset the robot to its default pose.
        """
    def setup_scene(self, target_position: typing.Optional[numpy.ndarray] = None) -> None:
        """
        Set up the scene with robot, target cube, and environment.
        
                Args:
                    target_position: Initial target position. If None, uses default.
                
        """
    def target_reached(self, threshold: float = 0.05) -> bool:
        """
        Check if the end effector has reached the target.
        
                Args:
                    threshold: Distance threshold to consider target reached.
        
                Returns:
                    True if target is reached, False otherwise.
                
        """
