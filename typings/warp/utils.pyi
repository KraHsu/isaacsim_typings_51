from __future__ import annotations
import _ctypes
from builtins import module as ModuleType
import cProfile as cProfile
import ctypes as ctypes
import numpy as np
import os as os
import sys as sys
import time as time
import typing
from typing import Any
import warnings as warnings
import warp as warp
import warp as wp
from warp.types import Array
from warp.types import type_repr
from warp.types import types_equal
__all__: list[str] = ['Any', 'Array', 'DType', 'Devicelike', 'MeshAdjacency', 'MeshEdge', 'ModuleType', 'ScopedCapture', 'ScopedDevice', 'ScopedMempool', 'ScopedMempoolAccess', 'ScopedPeerAccess', 'ScopedStream', 'ScopedTimer', 'TIMING_ALL', 'TIMING_GRAPH', 'TIMING_KERNEL', 'TIMING_KERNEL_BUILTIN', 'TIMING_MEMCPY', 'TIMING_MEMSET', 'TimingResult', 'array_cast', 'array_inner', 'array_scan', 'array_sum', 'broadcast_shapes', 'cProfile', 'check_p2p', 'copy_dense_volume_to_nano_vdb_f', 'copy_dense_volume_to_nano_vdb_i', 'copy_dense_volume_to_nano_vdb_v', 'create_warp_function', 'ctypes', 'map', 'mem_report', 'np', 'os', 'quat_between_vectors', 'radix_sort_pairs', 'runlength_encode', 'segmented_sort_pairs', 'sys', 'time', 'timing_begin', 'timing_end', 'timing_print', 'timing_result_t', 'transform_expand', 'type_repr', 'types_equal', 'warn', 'warnings', 'warnings_seen', 'warp', 'warp_showwarning', 'wp']
class MeshAdjacency:
    def __init__(self, indices, num_tris):
        ...
    def add_edge(self, i0, i1, o, f):
        ...
class MeshEdge:
    def __init__(self, v0, v1, o0, o1, f0, f1):
        ...
class ScopedCapture:
    def __enter__(self):
        ...
    def __exit__(self, exc_type, exc_value, traceback):
        ...
    def __init__(self, device: Devicelike = None, stream = None, force_module_load = None, external = False):
        ...
class ScopedDevice:
    """
    A context manager to temporarily change the current default device.
    
        For CUDA devices, this context manager makes the device's CUDA context
        current and restores the previous CUDA context on exit. This is handy when
        running Warp scripts as part of a bigger pipeline because it avoids any side
        effects of changing the CUDA context in the enclosed code.
    
        Attributes:
            device (Device): The device that will temporarily become the default
              device within the context.
            saved_device (Device): The previous default device. This is restored as
              the default device on exiting the context.
        
    """
    def __enter__(self):
        ...
    def __exit__(self, exc_type, exc_value, traceback):
        ...
    def __init__(self, device: Devicelike):
        """
        Initializes the context manager with a device.
        
                Args:
                    device: The device that will temporarily become the default device
                      within the context.
                
        """
class ScopedMempool:
    def __enter__(self):
        ...
    def __exit__(self, exc_type, exc_value, traceback):
        ...
    def __init__(self, device: Devicelike, enable: bool):
        ...
class ScopedMempoolAccess:
    def __enter__(self):
        ...
    def __exit__(self, exc_type, exc_value, traceback):
        ...
    def __init__(self, target_device: Devicelike, peer_device: Devicelike, enable: bool):
        ...
class ScopedPeerAccess:
    def __enter__(self):
        ...
    def __exit__(self, exc_type, exc_value, traceback):
        ...
    def __init__(self, target_device: Devicelike, peer_device: Devicelike, enable: bool):
        ...
class ScopedStream:
    """
    A context manager to temporarily change the current stream on a device.
    
        Attributes:
            stream (Stream or None): The stream that will temporarily become the device's
              default stream within the context.
            saved_stream (Stream): The device's previous current stream. This is
              restored as the device's current stream on exiting the context.
            sync_enter (bool): Whether to synchronize this context's stream with
              the device's previous current stream on entering the context.
            sync_exit (bool): Whether to synchronize the device's previous current
              with this context's stream on exiting the context.
            device (Device): The device associated with the stream.
        
    """
    def __enter__(self):
        ...
    def __exit__(self, exc_type, exc_value, traceback):
        ...
    def __init__(self, stream: wp.Stream | None, sync_enter: bool = True, sync_exit: bool = False):
        """
        Initializes the context manager with a stream and synchronization options.
        
                Args:
                    stream: The stream that will temporarily become the device's
                      default stream within the context.
                    sync_enter (bool): Whether to synchronize this context's stream with
                      the device's previous current stream on entering the context.
                    sync_exit (bool): Whether to synchronize the device's previous current
                      with this context's stream on exiting the context.
                
        """
class ScopedTimer:
    enabled: typing.ClassVar[bool] = True
    indent: typing.ClassVar[int] = -1
    def __enter__(self):
        ...
    def __exit__(self, exc_type, exc_value, traceback):
        ...
    def __init__(self, name: str, active: bool = True, print: bool = True, detailed: bool = False, dict: dict[str, list[float]] | None = None, use_nvtx: bool = False, color: int | str = 'rapids', synchronize: bool = False, cuda_filter: int = 0, report_func: typing.Callable[[list[TimingResult], str], None] | None = None, skip_tape: bool = False):
        """
        Context manager object for a timer
        
                Parameters:
                    name: Name of timer
                    active: Enables this timer
                    print: At context manager exit, print elapsed time to ``sys.stdout``
                    detailed: Collects additional profiling data using cProfile and calls ``print_stats()`` at context exit
                    dict: A dictionary of lists to which the elapsed time will be appended using ``name`` as a key
                    use_nvtx: If true, timing functionality is replaced by an NVTX range
                    color: ARGB value (e.g. 0x00FFFF) or color name (e.g. 'cyan') associated with the NVTX range
                    synchronize: Synchronize the CPU thread with any outstanding CUDA work to return accurate GPU timings
                    cuda_filter: Filter flags for CUDA activity timing, e.g. ``warp.TIMING_KERNEL`` or ``warp.TIMING_ALL``
                    report_func: A callback function to print the activity report.
                      If ``None``,  :func:`wp.timing_print() <timing_print>` will be used.
                    skip_tape: If true, the timer will not be recorded in the tape
        
                Attributes:
                    extra_msg (str): Can be set to a string that will be added to the printout at context exit.
                    elapsed (float): The duration of the ``with`` block used with this object
                    timing_results (list[TimingResult]): The list of activity timing results, if collection was requested using ``cuda_filter``
                
        """
class TimingResult:
    """
    Timing result for a single activity.
    """
    def __init__(self, device, name, filter, elapsed):
        ...
class timing_result_t(_ctypes.Structure):
    """
    CUDA timing struct for fetching values from C++
    """
    _fields_: typing.ClassVar[tuple] = (('context', ctypes.c_void_p), ('name', ctypes.c_char_p), ('filter', ctypes.c_int), ('elapsed', ctypes.c_float))
def array_cast(in_array, out_array, count = None):
    """
    Cast elements from one array to another array with a different data type.
    
        This function performs element-wise casting from the input array to the output array.
        The arrays must have the same number of dimensions and data type shapes. If they don't match,
        the arrays will be flattened and casting will be performed at the scalar level.
    
        Args:
            in_array (wp.array): Input array to cast from.
            out_array (wp.array): Output array to cast to. Must have the same device as in_array.
            count (int, optional): Number of elements to process. If None, processes entire array.
                                 For multi-dimensional arrays, partial casting is not supported.
    
        Raises:
            RuntimeError: If arrays have different devices or if attempting partial casting
                         on multi-dimensional arrays.
    
        Note:
            If the input and output arrays have the same data type, this function will
            simply copy the data without any conversion.
        
    """
def array_inner(a, b, out = None, count = None, axis = None):
    """
    Compute the inner product of two arrays.
    
        This function computes the dot product between two arrays, optionally along a specified axis.
        The operation can be performed on the entire arrays or along a specific dimension.
    
        Args:
            a (wp.array): First input array.
            b (wp.array): Second input array. Must match shape and type of a.
            out (wp.array, optional): Output array to store results. If None, a new array is created.
            count (int, optional): Number of elements to process. If None, processes entire arrays.
            axis (int, optional): Axis along which to compute inner product. If None, computes on flattened arrays.
    
        Returns:
            wp.array or float: The inner product result. Returns a float if axis is None and out is None,
                               otherwise returns the output array.
    
        Raises:
            RuntimeError: If array storage devices, sizes, or data types are incompatible.
        
    """
def array_scan(in_array, out_array, inclusive = True):
    """
    Perform a scan (prefix sum) operation on an array.
    
        This function computes the inclusive or exclusive scan of the input array and stores the result in the output array.
        The scan operation computes a running sum of elements in the array.
    
        Args:
            in_array (wp.array): Input array to scan. Must be of type int32 or float32.
            out_array (wp.array): Output array to store scan results. Must match input array type and size.
            inclusive (bool, optional): If True, performs an inclusive scan (includes current element in sum).
                                      If False, performs an exclusive scan (excludes current element). Defaults to True.
    
        Raises:
            RuntimeError: If array storage devices don't match, if storage size is insufficient, or if data types are unsupported.
        
    """
def array_sum(values, out = None, value_count = None, axis = None):
    """
    Compute the sum of array elements.
    
        This function computes the sum of array elements, optionally along a specified axis.
        The operation can be performed on the entire array or along a specific dimension.
    
        Args:
            values (wp.array): Input array to sum. Must be of type float32 or float64.
            out (wp.array, optional): Output array to store results. If None, a new array is created.
            value_count (int, optional): Number of elements to process. If None, processes entire array.
            axis (int, optional): Axis along which to compute sum. If None, computes sum of all elements.
    
        Returns:
            wp.array or float: The sum result. Returns a float if axis is None and out is None,
                               otherwise returns the output array.
    
        Raises:
            RuntimeError: If output array storage device or data type is incompatible with input array.
        
    """
def broadcast_shapes(shapes: list[tuple[int]]) -> tuple[int]:
    """
    Broadcast a list of shapes to a common shape.
    
        Following the broadcasting rules of NumPy, two shapes are compatible when:
        starting from the trailing dimension,
            1. the two dimensions are equal, or
            2. one of the dimensions is 1.
    
        Example:
            >>> broadcast_shapes([(3, 1, 4), (5, 4)])
            (3, 5, 4)
    
        Returns:
            tuple[int]: The broadcasted shape.
    
        Raises:
            ValueError: If the shapes are not broadcastable.
        
    """
def check_p2p():
    """
    Check if the machine is configured properly for peer-to-peer transfers.
    
        Returns:
            A Boolean indicating whether the machine is configured properly for peer-to-peer transfers.
            On Linux, this function attempts to determine if IOMMU is enabled and will return `False` if IOMMU is detected.
            On other operating systems, it always return `True`.
        
    """
def create_warp_function(func: typing.Callable) -> tuple[wp.Function, warp.context.Module]:
    """
    Create a Warp function from a Python function.
    
        Args:
            func (Callable): A Python function to be converted to a Warp function.
    
        Returns:
            wp.Function: A Warp function created from the input function.
        
    """
def map(func: typing.Callable | wp.Function, *inputs: Array[DType] | typing.Any, out: Array[DType] | list[Array[DType]] | None = None, return_kernel: bool = False, block_dim = 256, device: Devicelike = None) -> Array[DType] | list[Array[DType]] | wp.Kernel:
    """
    
        Map a function over the elements of one or more arrays.
    
        You can use a Warp function, a regular Python function, or a lambda expression to map it to a set of arrays.
    
        .. testcode::
    
            a = wp.array([1, 2, 3], dtype=wp.float32)
            b = wp.array([4, 5, 6], dtype=wp.float32)
            c = wp.array([7, 8, 9], dtype=wp.float32)
            result = wp.map(lambda x, y, z: x + 2.0 * y - z, a, b, c)
            print(result)
    
        .. testoutput::
    
            [2. 4. 6.]
    
        Clamp values in an array in place:
    
        .. testcode::
    
            xs = wp.array([-1.0, 0.0, 1.0], dtype=wp.float32)
            wp.map(wp.clamp, xs, -0.5, 0.5, out=xs)
            print(xs)
    
        .. testoutput::
    
            [-0.5  0.   0.5]
    
        Note that only one of the inputs must be a Warp array. For example, it is possible
        vectorize the function :func:`warp.transform_point` over a collection of points
        with a given input transform as follows:
    
        .. code-block:: python
    
            tf = wp.transform((1.0, 2.0, 3.0), wp.quat_rpy(0.2, -0.6, 0.1))
            points = wp.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]], dtype=wp.vec3)
            transformed = wp.map(wp.transform_point, tf, points)
    
        Besides regular Warp arrays, other array types, such as the ``indexedarray``, are supported as well:
    
        .. testcode::
    
            arr = wp.array(data=np.arange(10, dtype=np.float32))
            indices = wp.array([1, 3, 5, 7, 9], dtype=int)
            iarr = wp.indexedarray1d(arr, [indices])
            out = wp.map(lambda x: x * 10.0, iarr)
            print(out)
    
        .. testoutput::
    
            [10. 30. 50. 70. 90.]
    
        If multiple arrays are provided, the
        `NumPy broadcasting rules <https://numpy.org/doc/stable/user/basics.broadcasting.html>`_
        are applied to determine the shape of the output array.
        Two shapes are compatible when:
        starting from the trailing dimension,
    
        1. the two dimensions are equal, or
        2. one of the dimensions is 1.
    
        For example, given arrays of shapes ``(3, 1, 4)`` and ``(5, 4)``, the broadcasted
        shape is ``(3, 5, 4)``.
    
        If no array(s) are provided to the ``out`` argument, the output array(s) are created automatically.
        The data type(s) of the output array(s) are determined by the type of the return value(s) of
        the function. The ``requires_grad`` flag for an automatically created output array is set to ``True``
        if any of the input arrays have it set to ``True`` and the respective output array's ``dtype`` is a type that
        supports differentiation.
    
        Args:
            func (Callable | Function): The function to map over the arrays.
            *inputs (array | Any): The input arrays or values to pass to the function.
            out (array | list[array] | None): Optional output array(s) to store the result(s). If None, the output array(s) will be created automatically.
            return_kernel (bool): If True, only return the generated kernel without performing the mapping operation.
            block_dim (int): The block dimension for the kernel launch.
            device (Devicelike): The device on which to run the kernel.
    
        Returns:
            array | list[array] | Kernel:
                The resulting array(s) of the mapping. If ``return_kernel`` is True, only returns the kernel used for mapping.
        
    """
def mem_report():
    ...
def radix_sort_pairs(keys, values, count: int):
    """
    Sort key-value pairs using radix sort.
    
        This function sorts pairs of arrays based on the keys array, maintaining the key-value
        relationship. The sort is stable and operates in linear time.
        The `keys` and `values` arrays must be large enough to accommodate 2*`count` elements.
    
        Args:
            keys (wp.array): Array of keys to sort. Must be of type int32, float32, or int64.
            values (wp.array): Array of values to sort along with keys. Must be of type int32.
            count (int): Number of elements to sort.
    
        Raises:
            RuntimeError: If array storage devices don't match, if storage size is insufficient, or if data types are unsupported.
        
    """
def runlength_encode(values, run_values, run_lengths, run_count = None, value_count = None):
    """
    Perform run-length encoding on an array.
    
        This function compresses an array by replacing consecutive identical values with a single value
        and its count. For example, [1,1,1,2,2,3] becomes values=[1,2,3] and lengths=[3,2,1].
    
        Args:
            values (wp.array): Input array to encode. Must be of type int32.
            run_values (wp.array): Output array to store unique values. Must be at least value_count in size.
            run_lengths (wp.array): Output array to store run lengths. Must be at least value_count in size.
            run_count (wp.array, optional): Optional output array to store the number of runs.
                                           If None, returns the count as an integer.
            value_count (int, optional): Number of values to process. If None, processes entire array.
    
        Returns:
            int or wp.array: Number of runs if run_count is None, otherwise returns run_count array.
    
        Raises:
            RuntimeError: If array storage devices don't match, if storage size is insufficient, or if data types are unsupported.
        
    """
def segmented_sort_pairs(keys, values, count: int, segment_start_indices: wp.array(dtype=wp.int32), segment_end_indices: wp.array(dtype=wp.int32) = None):
    """
    Sort key-value pairs within segments.
    
        This function performs a segmented sort of key-value pairs, where the sorting is done independently within each segment.
        The segments are defined by their start and optionally end indices.
        The `keys` and `values` arrays must be large enough to accommodate 2*`count` elements.
    
        Args:
            keys: Array of keys to sort. Must be of type int32 or float32.
            values: Array of values to sort along with keys. Must be of type int32.
            count: Number of elements to sort.
            segment_start_indices: Array containing start index of each segment. Must be of type int32.
                If segment_end_indices is None, this array must have length at least num_segments + 1,
                and segment_end_indices will be inferred as segment_start_indices[1:].
                If segment_end_indices is provided, this array must have length at least num_segments.
            segment_end_indices: Optional array containing end index of each segment. Must be of type int32 if provided.
                If None, segment_end_indices will be inferred from segment_start_indices[1:].
                If provided, must have length at least num_segments.
    
        Raises:
            RuntimeError: If array storage devices don't match, if storage size is insufficient,
                         if segment_start_indices is not of type int32, or if data types are unsupported.
        
    """
def timing_begin(cuda_filter: int = 4294967295, synchronize: bool = True) -> None:
    """
    Begin detailed activity timing.
    
        Parameters:
            cuda_filter: Filter flags for CUDA activity timing, e.g. ``warp.TIMING_KERNEL`` or ``warp.TIMING_ALL``
            synchronize: Whether to synchronize all CUDA devices before timing starts
        
    """
def timing_end(synchronize: bool = True) -> list[TimingResult]:
    """
    End detailed activity timing.
    
        Parameters:
            synchronize: Whether to synchronize all CUDA devices before timing ends
    
        Returns:
            A list of :class:`TimingResult` objects for all recorded activities.
        
    """
def timing_print(results: list[TimingResult], indent: str = '') -> None:
    """
    Print timing results.
    
        Parameters:
            results: List of :class:`TimingResult` objects to print.
            indent: Optional indentation to prepend to all output lines.
        
    """
def transform_expand(t):
    ...
def warn(message, category = None, stacklevel = 1):
    ...
def warp_showwarning(message, category, filename, lineno, file = None, line = None):
    """
    Version of warnings.showwarning that always prints to sys.stdout.
    """
DType: typing.TypeVar  # value = ~DType
Devicelike: typing._UnionGenericAlias  # value = typing.Union[warp.context.Device, str, NoneType]
TIMING_ALL: int = 4294967295
TIMING_GRAPH: int = 16
TIMING_KERNEL: int = 1
TIMING_KERNEL_BUILTIN: int = 2
TIMING_MEMCPY: int = 4
TIMING_MEMSET: int = 8
_array_cast_kernel: warp.context.Kernel  # value = <warp.context.Kernel object>
copy_dense_volume_to_nano_vdb_f: warp.context.Kernel  # value = <warp.context.Kernel object>
copy_dense_volume_to_nano_vdb_i: warp.context.Kernel  # value = <warp.context.Kernel object>
copy_dense_volume_to_nano_vdb_v: warp.context.Kernel  # value = <warp.context.Kernel object>
quat_between_vectors: warp.context.Function  # value = <Function quat_between_vectors(a: vec3f, b: vec3f)>
warnings_seen: set = {(DeprecationWarning, 'The `warp.sim` module is deprecated and will be removed in v1.10. Please transition to using the forthcoming Newton library instead.')}
