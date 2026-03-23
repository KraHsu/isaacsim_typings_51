from __future__ import annotations
import isaacsim.core.experimental.prims.impl.articulation
from isaacsim.core.experimental.prims.impl.articulation import Articulation
from isaacsim.core.experimental.prims.impl.rigid_prim import RigidPrim
from isaacsim.core.experimental.utils.impl.transform import quaternion_conjugate
from isaacsim.core.experimental.utils.impl.transform import quaternion_multiplication
from isaacsim.core.experimental.utils import stage as stage_utils
from isaacsim.storage.native.nucleus import get_assets_root_path
import numpy as np
import numpy
import typing
import warp as wp
__all__: list[str] = ['Articulation', 'FrankaExperimental', 'RigidPrim', 'get_assets_root_path', 'np', 'quaternion_conjugate', 'quaternion_multiplication', 'stage_utils', 'wp']
class FrankaExperimental(isaacsim.core.experimental.prims.impl.articulation.Articulation):
    """
    Franka robot controller with inverse kinematics and gripper control.
    
        This class inherits from Articulation and provides high-level control commands for the Franka robot,
        including inverse kinematics for end-effector positioning and gripper control.
        It can either use an existing robot path or create a new one from USD assets.
        
    """
    __abstractmethods__: typing.ClassVar[frozenset]  # value = frozenset()
    _abc_impl: typing.ClassVar[_abc._abc_data]  # value = <_abc._abc_data object>
    def __init__(self, robot_path: str = '/World/robot', create_robot: bool = True, end_effector_link: typing.Optional[isaacsim.core.experimental.prims.impl.rigid_prim.RigidPrim] = None):
        """
        Initialize the Franka controller.
        
                Args:
                    robot_path: USD path where the robot should be created or exists. Defaults to "/World/robot".
                    create_robot: Whether to create a new robot from USD assets.
                    end_effector_link: The end effector rigid body link. If None, creates from robot_path.
        
                Raises:
                    ValueError: If create_robot is False but no robot exists at robot_path.
                
        """
    def close_gripper(self) -> None:
        """
        Close the gripper to the default closed position.
        """
    def differential_inverse_kinematics(self, jacobian_end_effector: numpy.ndarray, current_position: numpy.ndarray, current_orientation: numpy.ndarray, goal_position: numpy.ndarray, goal_orientation: typing.Optional[numpy.ndarray] = None, method: str = 'damped-least-squares', method_cfg: dict[str, float] = None) -> numpy.ndarray:
        """
        Compute the differential inverse kinematics (dIK) for a given end-effector Jacobian.
        
                This function calculates the change in joint positions (delta_q) needed to move the
                end-effector from its current pose (current_position, current_orientation) to a
                desired pose (goal_position, goal_orientation).
        
                Args:
                    jacobian_end_effector: The Jacobian matrix of the end-effector link.
                    current_position: The current position of the end-effector.
                    current_orientation: The current orientation of the end-effector as a quaternion [w, x, y, z].
                    goal_position: The desired position of the end-effector.
                    goal_orientation: The desired orientation of the end-effector as a quaternion [w, x, y, z].
                        If None, the goal orientation is assumed to be the same as the current orientation.
                    method: The method to use for computing the inverse kinematics.
                        Options: "singular-value-decomposition", "pseudoinverse", "transpose", "damped-least-squares".
                    method_cfg: Configuration for the selected method.
        
                Returns:
                    The computed delta joint positions [N, 7] for the arm joints.
        
                Raises:
                    ValueError: If an invalid IK method is specified.
                
        """
    def get_current_state(self) -> tuple[numpy.ndarray, numpy.ndarray, numpy.ndarray]:
        """
        Get current robot state including DOF positions and end effector pose.
        
                Returns:
                    A tuple containing:
                        - current_dof_positions: Current joint positions [N, 9]
                        - current_end_effector_position: Current end effector position [N, 3]
                        - current_end_effector_orientation: Current end effector orientation [N, 4] as quaternion
                
        """
    def get_downward_orientation(self) -> numpy.ndarray:
        """
        Get the standard downward-facing orientation for the end effector.
        
                Returns:
                    Quaternion [w, x, y, z] representing downward-facing orientation.
                
        """
    def open_gripper(self) -> None:
        """
        Open the gripper to the default open position.
        """
    def reset_to_default_pose(self) -> None:
        """
        Reset the robot to its default pose with open gripper.
        """
    def set_end_effector_pose(self, position: numpy.ndarray, orientation: numpy.ndarray, ik_method: str = 'damped-least-squares') -> None:
        """
        Set the end effector to a specific pose (position and orientation).
        
                This method uses inverse kinematics to move the end effector to the target pose.
                If no orientation is provided, uses a default downward-facing orientation.
        
                Args:
                    position: Target position [x, y, z] for the end effector.
                    orientation: Target orientation as quaternion [w, x, y, z].
                        If None, uses downward-facing orientation.
                    ik_method: The inverse kinematics method to use.
        
                Example:
        
                .. code-block:: python
        
                    # Set pose with default downward orientation
                    >>> robot.set_end_effector_pose([0.5, 0.0, 0.3])
        
                    # Set pose with specific orientation
                    >>> robot.set_end_effector_pose(
                    ...     position=[0.5, 0.0, 0.3],
                    ...     orientation=[0.0, 1.0, 0.0, 0.0]
                    ... )
                
        """
    def set_gripper_position(self, position: numpy.ndarray) -> None:
        """
        Set gripper to a specific position.
        
                Args:
                    position: Gripper position [finger1, finger2] where 0.0 is closed and 0.04 is open.
                
        """
