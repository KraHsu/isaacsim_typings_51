from __future__ import annotations
from isaacsim.core.experimental.objects.impl.mesh import Mesh
from isaacsim.core.experimental.objects.impl.shapes.plane import Plane
from isaacsim.core.experimental.prims.impl.geom_prim import GeomPrim
import isaacsim.core.experimental.prims.impl.xform_prim
from isaacsim.core.experimental.prims.impl.xform_prim import XformPrim
from isaacsim.core.experimental.utils import ops as ops_utils
from isaacsim.core.experimental.utils import stage as stage_utils
import numpy as np
import omni as omni
from pxr import PhysicsSchemaTools
from pxr import Usd
from pxr import UsdGeom
import typing
import warp as wp
__all__: list[str] = ['GeomPrim', 'GroundPlane', 'Mesh', 'PhysicsSchemaTools', 'Plane', 'Usd', 'UsdGeom', 'XformPrim', 'np', 'omni', 'ops_utils', 'stage_utils', 'wp']
class GroundPlane(isaacsim.core.experimental.prims.impl.xform_prim.XformPrim):
    """
    High level class for creating/wrapping ground plane prims.
    
        Ground plane prims have the following USD structure:
    
        .. code-block:: cpp
    
            Xform        // GroundPlane instance
              |-- Plane  // for collision and physics
              |-- Mesh   // for rendering, since Plane is unsupported by Hydra rendering
    
        .. note::
    
            This class creates or wraps (one of both) ground plane prims according to the following rules:
    
            * If the prim paths exist, a wrapper is placed over the ground plane prims.
            * If the prim paths do not exist, ground plane prims are created at each path and a wrapper is placed over them.
    
        Args:
            paths: Single path or list of paths to existing or non-existing (one of both) ground plane prims.
                Can include regular expressions for matching multiple prims.
            sizes: Sizes of the ground planes (shape ``(N, 1)``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                It has effect only when new ground plane prims are created. Ignored when wrapping existing prims.
            colors: Colors of the ground planes (shape ``(N, 3)``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                It has effect only when new ground plane prims are created. Ignored when wrapping existing prims.
            positions: Positions in the world frame (shape ``(N, 3)``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
            translations: Translations in the local frame (shape ``(N, 3)``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
            orientations: Orientations in the world frame (shape ``(N, 4)``, quaternion ``wxyz``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
            scales: Scales to be applied to the prims (shape ``(N, 3)``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
            reset_xform_op_properties: Whether to reset the transformation operation attributes of the prims to a standard set.
                See :py:meth:`reset_xform_op_properties` for more details.
    
        Raises:
            ValueError: If resulting paths are mixed (existing and non-existing prims) or invalid.
            AssertionError: If wrapped prims are not ground planes.
            AssertionError: If both positions and translations are specified.
    
        Example:
    
        .. code-block:: python
    
            >>> from isaacsim.core.experimental.objects import GroundPlane
            >>>
            >>> # given an empty USD stage with the /World Xform prim,
            >>> # create a ground plane at path: /World/ground_plane
            >>> prim = GroundPlane("/World/ground_plane")  # doctest: +NO_CHECK
            >>>
            >>> # create ground planes at paths: /World/prim_0, /World/prim_1, and /World/prim_2
            >>> paths = ["/World/prim_0", "/World/prim_1", "/World/prim_2"]
            >>> prims = GroundPlane(paths)  # doctest: +NO_CHECK
        
    """
    __abstractmethods__: typing.ClassVar[frozenset]  # value = frozenset()
    _abc_impl: typing.ClassVar[_abc._abc_data]  # value = <_abc._abc_data object>
    def __init__(self, paths: str | list[str], *, sizes: float | list | np.ndarray | wp.array = 100.0, colors: list | np.ndarray | wp.array = [0.5, 0.5, 0.5], positions: list | np.ndarray | wp.array | None = None, translations: list | np.ndarray | wp.array | None = None, orientations: list | np.ndarray | wp.array | None = None, scales: list | np.ndarray | wp.array | None = None, reset_xform_op_properties: bool = False) -> None:
        ...
    def apply_physics_materials(self, materials: type['PhysicsMaterial'] | list[type['PhysicsMaterial']], *, weaker_than_descendants: bool | list | np.ndarray | wp.array | None = None, indices: int | list | np.ndarray | wp.array | None = None) -> None:
        """
        Apply physics materials to the prims, and optionally, to their descendants.
        
                Backends: :guilabel:`usd`.
        
                Physics materials define properties like friction and restitution that affect how objects interact during collisions.
                If no physics material is defined, default values from Physics will be used.
        
                Args:
                    materials: Physics materials to be applied to the prims (shape ``(N)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    weaker_than_descendants: Boolean flags to indicate whether descendant materials should be overridden (shape ``(N, 1)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> from isaacsim.core.experimental.materials import RigidBodyMaterial
                    >>>
                    >>> # create a rigid body physics material
                    >>> material = RigidBodyMaterial(
                    ...     "/World/physics_material/aluminum",
                    ...     static_frictions=[1.1],
                    ...     dynamic_frictions=[0.4],
                    ...     restitutions=[0.1],
                    ... )
                    >>>
                    >>> # apply the material to all prims
                    >>> prims.apply_physics_materials(material)  # or [material]
                
        """
    def get_applied_physics_materials(self, *, indices: int | list | np.ndarray | wp.array | None = None) -> list[type['PhysicsMaterial'] | None]:
        """
        Get the applied physics materials.
        
                Backends: :guilabel:`usd`.
        
                Args:
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Returns:
                    List of applied physics materials (shape ``(N,)``). If a prim does not have a material, ``None`` is returned.
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # get the applied material path of the first prim
                    >>> physics_material = prims.get_applied_physics_materials(indices=[0])[0]
                    >>> physics_material.paths[0]
                    '/World/physics_material/aluminum'
                
        """
    def get_enabled_collisions(self, *, indices: int | list | np.ndarray | wp.array | None = None) -> wp.array:
        """
        Get the enabled state of the collision API of the prims.
        
                Backends: :guilabel:`usd`.
        
                Args:
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Returns:
                    Boolean flags indicating if the collision API is enabled (shape ``(N, 1)``).
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # get the collision enabled state of all prims after disabling it for the second prim
                    >>> prims.set_enabled_collisions([False], indices=[1])
                    >>> print(prims.get_enabled_collisions())
                    [[ True]
                     [False]
                     [ True]]
                
        """
    def get_offsets(self, *, indices: int | list | np.ndarray | wp.array | None = None) -> tuple[wp.array, wp.array]:
        """
        Get the contact and rest offsets for collision detection between prims.
        
                Backends: :guilabel:`usd`.
        
                Shapes whose distance is less than the sum of their contact offset values will generate contacts.
                The rest offset determines the distance at which two shapes will come to rest.
                Search for *Advanced Collision Detection* in |physx_docs| for more details.
        
                Args:
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Returns:
                    Two-elements tuple. 1) The contact offsets (shape ``(N, 1)``). 2) The rest offsets (shape ``(N, 1)``).
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # get the offsets of all prims
                    >>> contact_offsets, rest_offsets = prims.get_offsets()
                    >>> contact_offsets.shape, rest_offsets.shape
                    ((3, 1), (3, 1))
                    >>>
                    >>> # get the offsets of the second prim
                    >>> contact_offsets, rest_offsets = prims.get_offsets(indices=[1])
                    >>> contact_offsets.shape, rest_offsets.shape
                    ((1, 1), (1, 1))
                
        """
    def get_torsional_patch_radii(self, *, indices: int | list | np.ndarray | wp.array | None = None, minimum: bool = False) -> wp.array:
        """
        Get the torsional patch radii of the contact patches used to apply torsional frictions.
        
                Backends: :guilabel:`usd`.
        
                Search for *Torsional Patch Radius* in |physx_docs| for more details.
        
                Args:
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
                    minimum: Whether to get the minimum torsional patch radii instead of the standard ones.
        
                Returns:
                    The (minimum) torsional patch radii (shape ``(N, 1)``).
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # get the torsional patch radii of all prims
                    >>> radii = prims.get_torsional_patch_radii()
                    >>> radii.shape
                    (3, 1)
                    >>>
                    >>> # get the torsional patch radii of second prim
                    >>> radii = prims.get_torsional_patch_radii(indices=[1])
                    >>> radii.shape
                    (1, 1)
                
        """
    def set_enabled_collisions(self, enabled: bool | list | np.ndarray | wp.array, *, indices: int | list | np.ndarray | wp.array | None = None) -> None:
        """
        Enable or disable the collision API of the prims.
        
                Backends: :guilabel:`usd`.
        
                When disabled, the prims will not participate in collision detection.
        
                Args:
                    enabled: Boolean flags to enable/disable collision APIs (shape ``(N, 1)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # enable the collision API for all prims
                    >>> prims.set_enabled_collisions([True])
                    >>>
                    >>> # disable the collision API for the first and last prims
                    >>> prims.set_enabled_collisions([False], indices=[0, 2])
                
        """
    def set_offsets(self, contact_offsets: float | list | np.ndarray | wp.array = None, rest_offsets: float | list | np.ndarray | wp.array = None, *, indices: int | list | np.ndarray | wp.array | None = None) -> None:
        """
        Set the contact and rest offsets for collision detection between prims.
        
                Backends: :guilabel:`usd`.
        
                Shapes whose distance is less than the sum of their contact offset values will generate contacts.
                The rest offset determines the distance at which two shapes will come to rest.
                Search for *Advanced Collision Detection* in |physx_docs| for more details.
        
                .. warning::
        
                    The contact offset must be positive and greater than the rest offset.
        
                Args:
                    contact_offsets: Contact offsets of the collision shapes (shape ``(N, 1)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    rest_offsets: Rest offsets of the collision shapes (shape ``(N, 1)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Raises:
                    AssertionError: If neither contact_offsets nor rest_offsets are specified.
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # set same offsets (contact: 0.005, rest: 0.001) for all prims
                    >>> prims.set_offsets(contact_offsets=[0.005], rest_offsets=[0.001])
                    >>>
                    >>> # set only the rest offsets for the second prim
                    >>> prims.set_offsets(rest_offsets=[0.002], indices=[1])
                
        """
    def set_torsional_patch_radii(self, radii: float | list | np.ndarray | wp.array, *, indices: int | list | np.ndarray | wp.array | None = None, minimum: bool = False) -> None:
        """
        Set the torsional patch radii of the contact patches used to apply torsional frictions.
        
                Backends: :guilabel:`usd`.
        
                Search for *Torsional Patch Radius* in |physx_docs| for more details.
        
                Args:
                    radii: Torsional patch radii (shape ``(N, 1)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
                    minimum: Whether to set the minimum torsional patch radii instead of the standard ones.
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # set the torsional patch radii for all prims
                    >>> prims.set_torsional_patch_radii([0.1])
                    >>>
                    >>> # set the torsional patch radii for the first and last prims
                    >>> prims.set_torsional_patch_radii([0.2], indices=[0, 2])
                
        """
    @property
    def meshes(self) -> Mesh:
        """
        Mesh instance that encapsulated the USD Mesh prims that compose the ground planes.
        
                Returns:
                    Mesh instance.
        
                Example:
        
                .. code-block:: python
        
                    >>> prims.meshes
                    <isaacsim.core.experimental.objects.impl.mesh.Mesh object at 0x...>
                
        """
    @property
    def planes(self) -> Plane:
        """
        Plane instance that encapsulated the USD Plane prims that compose the ground planes.
        
                Returns:
                    Plane instance.
        
                Example:
        
                .. code-block:: python
        
                    >>> prims.planes
                    <isaacsim.core.experimental.objects.impl.shapes.plane.Plane object at 0x...>
                
        """
def _check_and_get_composite_prims(stage: Usd.Stage, path: str) -> tuple[str, str]:
    ...
