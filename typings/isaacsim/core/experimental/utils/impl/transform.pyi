from __future__ import annotations
from isaacsim.core.experimental.utils.impl import ops as ops_utils
import numpy as np
import typing
import warp as wp
import warp.context
__all__: list[str] = ['euler_angles_to_quaternion', 'euler_angles_to_rotation_matrix', 'np', 'ops_utils', 'quaternion_conjugate', 'quaternion_multiplication', 'quaternion_to_rotation_matrix', 'rotation_matrix_to_quaternion', 'wp']
def euler_angles_to_quaternion(euler_angles: list | np.ndarray | wp.array, *, degrees: bool = False, extrinsic: bool = True, dtype: type | None = None, device: str | wp.context.Device | None = None) -> wp.array:
    """
    Convert Euler angles to quaternion.
    
        Args:
            euler_angles: Euler XYZ angles or batch of Euler angles with shape (..., 3).
            degrees: Whether input angles are in degrees. Defaults to False.
            extrinsic: True if the euler angles follows the extrinsic angles
                convention (equivalent to ZYX ordering but returned in the reverse) and False if it follows
                the intrinsic angles conventions (equivalent to XYZ ordering). Defaults to True.
            dtype: Data type of the output array. If ``None``, the data type of the input is used.
            device: Device to place the output array on. If ``None``, the default device is used,
                unless the input is a Warp array (in which case the input device is used).
    
        Returns:
            Quaternion (w, x, y, z) or batch of quaternions with shape (..., 4).
    
        Example:
    
        .. code-block:: python
    
            >>> import isaacsim.core.experimental.utils.transform as transform_utils
            >>> import numpy as np
            >>>
            >>> # Convert 90 degree rotation around Y axis
            >>> euler = np.array([0, np.pi/2, 0])
            >>> quaternion = transform_utils.euler_angles_to_quaternion(euler)  # doctest: +NO_CHECK
            >>> quaternion.numpy()
            array([0.70710678, 0.        , 0.70710678, 0.        ])
        
    """
def euler_angles_to_rotation_matrix(euler_angles: list | np.ndarray | wp.array, *, degrees: bool = False, extrinsic: bool = True, dtype: type | None = None, device: str | wp.context.Device | None = None) -> wp.array:
    """
    Convert Euler XYZ or ZYX angles to rotation matrix.
    
        Args:
            euler_angles: Euler angles or batch of Euler angles with shape (..., 3).
            degrees: Whether passed angles are in degrees. Defaults to False.
            extrinsic: True if the euler angles follows the extrinsic angles
                convention (equivalent to ZYX ordering but returned in the reverse) and False if it follows
                the intrinsic angles conventions (equivalent to XYZ ordering). Defaults to True.
            dtype: Data type of the output array. If ``None``, the data type of the input is used.
            device: Device to place the output array on. If ``None``, the default device is used,
                unless the input is a Warp array (in which case the input device is used).
    
        Returns:
            A 3x3 rotation matrix or batch of 3x3 rotation matrices with shape (..., 3, 3).
    
        Example:
    
        .. code-block:: python
    
            >>> import isaacsim.core.experimental.utils.transform as transform_utils
            >>> import numpy as np
            >>>
            >>> # Zero rotation
            >>> euler = np.array([0, 0, 0])
            >>> rotation_matrix = transform_utils.euler_angles_to_rotation_matrix(euler)  # doctest: +NO_CHECK
            >>> rotation_matrix.numpy()
            array([[1., 0., 0.],
                   [0., 1., 0.],
                   [0., 0., 1.]], dtype=float32)
        
    """
def quaternion_conjugate(quaternion: list | np.ndarray | wp.array, *, dtype: type | None = None, device: str | wp.context.Device | None = None) -> wp.array:
    """
    Compute quaternion conjugate by negating the vector part.
    
        Quaternion conjugate is used to compute the inverse rotation.
        For unit quaternions, conjugate equals inverse.
    
        Args:
            quaternion: Quaternion or batch of quaternions with shape (..., 4) in [w, x, y, z] format.
            dtype: Data type of the output array. If ``None``, the data type of the input is used.
            device: Device to place the output array on. If ``None``, the default device is used,
                unless the input is a Warp array (in which case the input device is used).
    
        Returns:
            Conjugate quaternion with shape (..., 4).
    
        Example:
    
        .. code-block:: python
    
            >>> import isaacsim.core.experimental.utils.transform as transform_utils
            >>> import numpy as np
            >>>
            >>> # Conjugate of a simple rotation quaternion
            >>> quaternion = np.array([0.7071, 0.7071, 0.0, 0.0])  # 90 deg around X
            >>> conjugate = transform_utils.quaternion_conjugate(quaternion)  # doctest: +NO_CHECK
            >>> conjugate.numpy()
            array([ 0.7071, -0.7071,  0.    ,  0.    ])
        
    """
def quaternion_multiplication(first_quaternion: list | np.ndarray | wp.array, second_quaternion: list | np.ndarray | wp.array, *, dtype: type | None = None, device: str | wp.context.Device | None = None) -> wp.array:
    """
    Multiply two quaternions using Hamilton product.
    
        Quaternion multiplication is used for combining rotations.
        Input quaternions are in [w, x, y, z] format.
    
        Args:
            first_quaternion: First quaternion or batch of quaternions with shape (..., 4) in [w, x, y, z] format.
            second_quaternion: Second quaternion or batch of quaternions with shape (..., 4) in [w, x, y, z] format.
            dtype: Data type of the output array. If ``None``, the data type of the first input is used.
            device: Device to place the output array on. If ``None``, the default device is used,
                unless the input is a Warp array (in which case the input device is used).
    
        Returns:
            Result of quaternion multiplication with shape (..., 4).
    
        Example:
    
        .. code-block:: python
    
            >>> import isaacsim.core.experimental.utils.transform as transform_utils
            >>> import numpy as np
            >>>
            >>> # Identity quaternion multiplied with itself
            >>> identity = np.array([1.0, 0.0, 0.0, 0.0])
            >>> result = transform_utils.quaternion_multiplication(identity, identity)  # doctest: +NO_CHECK
            >>> result.numpy()
            array([1., 0., 0., 0.])
        
    """
def quaternion_to_rotation_matrix(quaternion: list | np.ndarray | wp.array, *, dtype: type | None = None, device: str | wp.context.Device | None = None) -> wp.array:
    """
    Convert quaternion to rotation matrix.
    
        Converts quaternions in [w, x, y, z] format to 3x3 rotation matrices
        using the standard quaternion-to-matrix formula.
    
        Args:
            quaternion: Quaternion or batch of quaternions with shape (..., 4) in [w, x, y, z] format.
            dtype: Data type of the output array. If ``None``, the data type of the input is used.
            device: Device to place the output array on. If ``None``, the default device is used,
                unless the input is a Warp array (in which case the input device is used).
    
        Returns:
            A 3x3 rotation matrix or batch of 3x3 rotation matrices with shape (..., 3, 3).
    
        Example:
    
        .. code-block:: python
    
            >>> import isaacsim.core.experimental.utils.transform as transform_utils
            >>> import numpy as np
            >>>
            >>> # Identity quaternion to rotation matrix
            >>> identity = np.array([1.0, 0.0, 0.0, 0.0])
            >>> rotation_matrix = transform_utils.quaternion_to_rotation_matrix(identity)  # doctest: +NO_CHECK
            >>> rotation_matrix.numpy()
            array([[1., 0., 0.],
                   [0., 1., 0.],
                   [0., 0., 1.]])
        
    """
def rotation_matrix_to_quaternion(rotation_matrix: list | np.ndarray | wp.array, *, dtype: type | None = None, device: str | wp.context.Device | None = None) -> wp.array:
    """
    Convert rotation matrix to quaternion.
    
        Args:
            rotation_matrix: A 3x3 rotation matrix or batch of 3x3 rotation matrices with shape (..., 3, 3).
            dtype: Data type of the output array. If ``None``, the data type of the input is used.
            device: Device to place the output array on. If ``None``, the default device is used,
                unless the input is a Warp array (in which case the input device is used).
    
        Returns:
            Quaternion (w, x, y, z) or batch of quaternions with shape (..., 4).
    
        Example:
    
        .. code-block:: python
    
            >>> import isaacsim.core.experimental.utils.transform as transform_utils
            >>> import numpy as np
            >>>
            >>> # Identity matrix to quaternion
            >>> identity = np.eye(3)
            >>> quaternion = transform_utils.rotation_matrix_to_quaternion(identity)  # doctest: +NO_CHECK
            >>> quaternion.numpy()
            array([1., 0., 0., 0.])
        
    """
_wk_euler_angles_to_rotation_matrix: warp.context.Kernel  # value = <warp.context.Kernel object>
_wk_quaternion_conjugate: warp.context.Kernel  # value = <warp.context.Kernel object>
_wk_quaternion_multiplication: warp.context.Kernel  # value = <warp.context.Kernel object>
_wk_quaternion_to_rotation_matrix: warp.context.Kernel  # value = <warp.context.Kernel object>
_wk_rotation_matrix_to_quaternion: warp.context.Kernel  # value = <warp.context.Kernel object>
