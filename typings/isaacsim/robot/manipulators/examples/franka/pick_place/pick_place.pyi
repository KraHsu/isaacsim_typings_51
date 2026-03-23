from __future__ import annotations
from isaacsim.core.experimental.materials.impl.visual_materials.preview_surface import PreviewSurfaceMaterial
from isaacsim.core.experimental.objects.impl.shapes.cube import Cube
from isaacsim.core.experimental.prims.impl.geom_prim import GeomPrim
from isaacsim.core.experimental.prims.impl.rigid_prim import RigidPrim
from isaacsim.core.experimental.utils import stage as stage_utils
from isaacsim.robot.manipulators.examples.franka.franka_experimental import FrankaExperimental
from isaacsim.storage.native.nucleus import get_assets_root_path
import numpy as np
__all__: list[str] = ['Cube', 'FrankaExperimental', 'FrankaPickPlace', 'GeomPrim', 'PreviewSurfaceMaterial', 'RigidPrim', 'get_assets_root_path', 'np', 'stage_utils']
class FrankaPickPlace:
    """
    Simple, direct Franka pick-and-place controller.
    
        No complex inheritance, no RL concepts, no task wrappers.
        Just straightforward robot control that's easy to understand and modify.
        
    """
    def __init__(self, events_dt: typing.Optional[typing.List[float]] = None):
        """
        Initialize the FrankaPickPlace controller.
        
                Sets up initial state variables for the state machine.
        
                Args:
                    events_dt: List of step counts for each phase. If None, uses default values.
                
        """
    def forward(self, ik_method: str = 'damped-least-squares') -> bool:
        """
        Execute one step of the pick-and-place operation using the specified IK method.
        
                Args:
                    ik_method: The inverse kinematics method to use. Defaults to "damped-least-squares".
        
                Returns:
                    True if a step was executed, False if the sequence is complete.
                
        """
    def is_done(self) -> bool:
        """
        Check if the pick-and-place sequence is complete.
        
                Returns:
                    True if the state machine reached the last phase. Otherwise False.
                
        """
    def reset(self, cube_position: typing.Optional[numpy.ndarray] = None, cube_orientation: typing.Optional[numpy.ndarray] = None):
        """
        Reset the entire pick-and-place system to initial state.
        
                This is the main reset function that resets both robot and cube.
                Use this for complete system reset.
        
                Args:
                    cube_position: Optional new position for the cube. If None, uses initial position.
                    cube_orientation: Optional new orientation for the cube. If None, uses initial orientation.
                
        """
    def reset_cube(self, position: typing.Optional[numpy.ndarray] = None, orientation: typing.Optional[numpy.ndarray] = None):
        """
        Reset the cube to its initial position and orientation.
        
                Args:
                    position: Optional new position for the cube. If None, uses initial position.
                    orientation: Optional new orientation for the cube. If None, uses initial orientation.
                
        """
    def reset_robot(self):
        """
        Reset the robot to its default state.
        
                Resets the robot's joint positions to the default configuration
                and resets the state machine to the beginning.
                
        """
    def setup_scene(self, cube_initial_position: typing.Optional[numpy.ndarray] = None, cube_initial_orientation: typing.Optional[numpy.ndarray] = None, cube_size: typing.Optional[numpy.ndarray] = None, target_position: typing.Optional[numpy.ndarray] = None, offset: typing.Optional[numpy.ndarray] = None) -> None:
        """
        Set up the scene with robot and cube.
        
                Creates and adds a Franka robot and a dynamic cube to the simulation world.
                Sets default values for positions and sizes if not provided.
        
                Args:
                    cube_initial_position: Initial cube position [x, y, z]. Defaults to [0.5, 0.0, 0.0258].
                    cube_initial_orientation: Initial cube orientation as quaternion [w, x, y, z]. Defaults to [1, 0, 0, 0].
                    cube_size: Cube dimensions [w, h, d]. Defaults to [0.0515, 0.0515, 0.0515].
                    target_position: Target position for placing [x, y, z]. Defaults to [-0.3, -0.3, cube_height/2].
                    offset: Additional offset to apply to target position [x, y, z]. Defaults to [0, 0, 0].
                
        """
