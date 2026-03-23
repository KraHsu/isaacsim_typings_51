from __future__ import annotations
import isaacsim.core.experimental.objects.impl.shapes.shape
from isaacsim.core.experimental.objects.impl.shapes.shape import Shape
from isaacsim.core.experimental.utils import ops as ops_utils
from isaacsim.core.experimental.utils import stage as stage_utils
import numpy as np
from pxr import Gf
from pxr import Usd
from pxr import UsdGeom
import typing
import warp as wp
__all__: list[str] = ['Gf', 'Plane', 'Shape', 'Usd', 'UsdGeom', 'np', 'ops_utils', 'stage_utils', 'wp']
class Plane(isaacsim.core.experimental.objects.impl.shapes.shape.Shape):
    """
    High level class for creating/wrapping USD Plane (primitive plane centered at the origin) prims.
    
        .. warning::
    
            USD Plane is currently not supported by Omniverse Hydra rendering.
            Authoring operations can still be applied, but there will be no rendering in the viewport.
    
        .. note::
    
            This class creates or wraps (one of both) USD Plane prims according to the following rules:
    
            * If the prim paths exist, a wrapper is placed over the USD Plane prims.
            * If the prim paths do not exist, USD Plane prims are created at each path and a wrapper is placed over them.
    
        Args:
            paths: Single path or list of paths to existing or non-existing (one of both) USD prims.
                Can include regular expressions for matching multiple prims.
            widths: Widths (shape ``(N, 1)``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
            lengths: Lengths (plane's length) (shape ``(N, 1)``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
            axes: Axes (plane's axis along which the surface is aligned) (shape ``(N,)``).
                If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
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
            AssertionError: If wrapped prims are not USD Plane.
            AssertionError: If both positions and translations are specified.
    
        Example:
    
        .. code-block:: python
    
            >>> from isaacsim.core.experimental.objects import Plane
            >>>
            >>> # given an empty USD stage with the /World Xform prim,
            >>> # create planes at paths: /World/prim_0, /World/prim_1, and /World/prim_2
            >>> paths = ["/World/prim_0", "/World/prim_1", "/World/prim_2"]
            >>> prims = Plane(paths)  # doctest: +NO_CHECK
        
    """
    __abstractmethods__: typing.ClassVar[frozenset]  # value = frozenset()
    _abc_impl: typing.ClassVar[_abc._abc_data]  # value = <_abc._abc_data object>
    @staticmethod
    def are_of_type(paths: str | Usd.Prim | list[str | Usd.Prim]) -> wp.array:
        """
        Check if the prims at the given paths are valid for creating Shape instances of this type.
        
                Backends: :guilabel:`usd`.
        
                .. warning::
        
                    Since this method is static, the output is always on the CPU.
        
                Args:
                    paths: Prim paths (or prims) to check for.
        
                Returns:
                    Boolean flags indicating if the prims are valid for creating Shape instances.
        
                Example:
        
                .. code-block:: python
        
                    >>> # check if the following prims at paths are valid for creating instances
                    >>> result = Plane.are_of_type(["/World", "/World/prim_0"])
                    >>> print(result)
                    [False  True]
                
        """
    @staticmethod
    def update_extents(geoms: list[UsdGeom.Plane]) -> None:
        """
        Update the gprims' extents.
        
                Backends: :guilabel:`usd`.
        
                Args:
                    geoms: Geoms to process.
                
        """
    def __init__(self, paths: str | list[str], *, widths: float | list | np.ndarray | wp.array | None = None, lengths: float | list | np.ndarray | wp.array | None = None, axes: typing.Literal['X', 'Y', 'Z'] | list[typing.Literal['X', 'Y', 'Z']] | None = None, positions: list | np.ndarray | wp.array | None = None, translations: list | np.ndarray | wp.array | None = None, orientations: list | np.ndarray | wp.array | None = None, scales: list | np.ndarray | wp.array | None = None, reset_xform_op_properties: bool = False) -> None:
        ...
    def get_axes(self, *, indices: int | list | np.ndarray | wp.array | None = None) -> list[typing.Literal['X', 'Y', 'Z']]:
        """
        Get the axes (plane's axis along which the surface is aligned) of the prims.
        
                Backends: :guilabel:`usd`.
        
                Args:
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Returns:
                    The axes (shape ``(N,)``).
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # get the axes of all prims
                    >>> axes = prims.get_axes()
                    >>> axes
                    ['Z', 'Z', 'Z']
                    >>>
                    >>> # get the axes of the first and last prims
                    >>> axes = prims.get_axes(indices=[0, 2])
                    >>> axes
                    ['Z', 'Z']
                
        """
    def get_lengths(self, *, indices: int | list | np.ndarray | wp.array | None = None) -> wp.array:
        """
        Get the lengths of the prims.
        
                Backends: :guilabel:`usd`.
        
                The length aligns to the y-axis when axis is ``'X'`` or ``'Z'``, or to the z-axis when axis is ``'Y'``.
        
                Args:
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Returns:
                    The lengths (shape ``(N, 1)``).
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # get the lengths of all prims
                    >>> lengths = prims.get_lengths()
                    >>> lengths.shape
                    (3, 1)
                    >>>
                    >>> # get the lengths of the first and last prims
                    >>> lengths = prims.get_lengths(indices=[0, 2])
                    >>> lengths.shape
                    (2, 1)
                
        """
    def get_widths(self, *, indices: int | list | np.ndarray | wp.array | None = None) -> wp.array:
        """
        Get the widths of the prims.
        
                Backends: :guilabel:`usd`.
        
                The width aligns to the x-axis when axis is ``'Y'`` or ``'Z'``, or to the z-axis when axis is ``'X'``.
        
                Args:
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Returns:
                    The widths (shape ``(N, 1)``).
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # get the widths of all prims
                    >>> widths = prims.get_widths()
                    >>> widths.shape
                    (3, 1)
                    >>>
                    >>> # get the widths of the first and last prims
                    >>> widths = prims.get_widths(indices=[0, 2])
                    >>> widths.shape
                    (2, 1)
                
        """
    def set_axes(self, axes: typing.Literal['X', 'Y', 'Z'] | list[typing.Literal['X', 'Y', 'Z']], *, indices: int | list | np.ndarray | wp.array | None = None) -> None:
        """
        Set the axes (plane's axis along which the surface is aligned) of the prims.
        
                Backends: :guilabel:`usd`.
        
                Args:
                    axes: Axes (shape ``(N,)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
                    AssertionError: Invalid axis token.
        
                Example:
        
                .. code-block:: python
        
                    >>> # set a different axis for each prim
                    >>> prims.set_axes(axes=["X", "Y", "Z"])
                    >>>
                    >>> # set the axis for the second prim
                    >>> prims.set_axes(axes=["X"], indices=[1])
                
        """
    def set_lengths(self, lengths: float | list | np.ndarray | wp.array, *, indices: int | list | np.ndarray | wp.array | None = None) -> None:
        """
        Set the lengths of the prims.
        
                Backends: :guilabel:`usd`.
        
                The length aligns to the y-axis when axis is ``'X'`` or ``'Z'``, or to the z-axis when axis is ``'Y'``.
        
                Args:
                    lengths: Lengths (shape ``(N, 1)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # set same lengths for all prims
                    >>> prims.set_lengths(lengths=[0.1])
                    >>>
                    >>> # set only the length for the second prim
                    >>> prims.set_lengths(lengths=[0.2], indices=[1])
                
        """
    def set_widths(self, widths: float | list | np.ndarray | wp.array, *, indices: int | list | np.ndarray | wp.array | None = None) -> None:
        """
        Set the widths of the prims.
        
                Backends: :guilabel:`usd`.
        
                The width aligns to the x-axis when axis is ``'Y'`` or ``'Z'``, or to the z-axis when axis is ``'X'``.
        
                Args:
                    widths: Widths (shape ``(N, 1)``).
                        If the input shape is smaller than expected, data will be broadcasted (following NumPy broadcast rules).
                    indices: Indices of prims to process (shape ``(N,)``). If not defined, all wrapped prims are processed.
        
                Raises:
                    AssertionError: Wrapped prims are not valid.
        
                Example:
        
                .. code-block:: python
        
                    >>> # set same widths for all prims
                    >>> prims.set_widths(widths=[0.1])
                    >>>
                    >>> # set only the width for the second prim
                    >>> prims.set_widths(widths=[0.2], indices=[1])
                
        """
_MSG_PRIM_NOT_VALID: str = 'Instance is not valid. This is most likely because some of the wrapped prims have been removed from the stage, or because the instance has been deleted'
