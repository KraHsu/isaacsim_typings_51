from __future__ import annotations
import builtins as builtins
from builtins import float as u
import ctypes as ctypes
import functools as functools
import inspect as inspect
import math as math
import numpy
import numpy as np
from numpy import typing as npt
import struct as struct
import typing
from typing import Any
from typing import Generic
from typing import NamedTuple
from typing import TypeVar
from typing import get_args
from typing import get_origin
import warp as warp
from warp.codegen import Reference
from warp.codegen import Var
from warp.codegen import get_arg_value
from warp.codegen import strip_reference
from warp.context import add_builtin
from warp.fabric import fabricarray
from warp.fabric import indexedfabricarray
from warp.fabric import indexedfabricarray as array_type
from warp.types import Array
from warp.types import Bvh
from warp.types import BvhQuery
from warp.types import HashGrid
from warp.types import HashGridQuery
from warp.types import MarchingCubes
from warp.types import Matrix
from warp.types import Mesh
from warp.types import MeshQueryAABB
from warp.types import MeshQueryPoint
from warp.types import MeshQueryRay
from warp.types import Quaternion
from warp.types import Tile
from warp.types import Transformation
from warp.types import Vector
from warp.types import Volume
from warp.types import adj_batched_matmul
from warp.types import adj_matmul
from warp.types import array
from warp.types import array1d
from warp.types import array2d
from warp.types import array3d
from warp.types import array4d
from warp.types import array_ctype_from_interface
from warp.types import array_t
from warp.types import array_type_id
from warp.types import batched_matmul
from warp.types import bool
from warp.types import check_array_shape
from warp.types import check_index_array
from warp.types import constant
from warp.types import dtype_from_numpy
from warp.types import dtype_to_numpy
from warp.types import float16
from warp.types import float32
from warp.types import float64
from warp.types import float_base
from warp.types import float_to_half_bits
from warp.types import from_ipc_handle
from warp.types import from_ptr
from warp.types import get_signature
from warp.types import get_type_code
from warp.types import half_bits_to_float
from warp.types import indexedarray
from warp.types import indexedarray1d
from warp.types import indexedarray2d
from warp.types import indexedarray3d
from warp.types import indexedarray4d
from warp.types import indexedarray_t
from warp.types import infer_argument_types
from warp.types import int16
from warp.types import int32
from warp.types import int64
from warp.types import int8
from warp.types import int_base
from warp.types import is_array
from warp.types import is_float
from warp.types import is_generic_signature
from warp.types import is_int
from warp.types import is_tile
from warp.types import is_tuple
from warp.types import is_value
from warp.types import launch_bounds_t
from warp.types import mat22d
from warp.types import mat22f
from warp.types import mat22f as mat22
from warp.types import mat22h
from warp.types import mat33d
from warp.types import mat33f as mat33
from warp.types import mat33f
from warp.types import mat33h
from warp.types import mat44d
from warp.types import mat44f as mat44
from warp.types import mat44f
from warp.types import mat44h
from warp.types import matmul
from warp.types import matrix
from warp.types import noncontiguous_array_base
from warp.types import np_dtype_is_compatible
from warp.types import quatd
from warp.types import quaternion
from warp.types import quatf
from warp.types import quatf as quat
from warp.types import quath
from warp.types import range_t
from warp.types import safe_len
from warp.types import scalar_base
from warp.types import scalar_short_name
from warp.types import scalars_equal
from warp.types import seq_match_ellipsis
from warp.types import shape_t
from warp.types import spatial_matrixd
from warp.types import spatial_matrixf as spatial_matrix
from warp.types import spatial_matrixf
from warp.types import spatial_matrixh
from warp.types import spatial_vectord
from warp.types import spatial_vectorf as spatial_vector
from warp.types import spatial_vectorf
from warp.types import spatial_vectorh
from warp.types import strides_from_shape
from warp.types import tile
from warp.types import transformation
from warp.types import transformd
from warp.types import transformf as transform
from warp.types import transformf
from warp.types import transformh
from warp.types import tuple_t
from warp.types import type_ctype
from warp.types import type_is_float
from warp.types import type_is_generic
from warp.types import type_is_generic_scalar
from warp.types import type_is_int
from warp.types import type_is_matrix
from warp.types import type_is_quaternion
from warp.types import type_is_transformation
from warp.types import type_is_value
from warp.types import type_is_vector
from warp.types import type_length
from warp.types import type_matches_template
from warp.types import type_repr
from warp.types import type_scalar_type
from warp.types import type_size
from warp.types import type_size_in_bytes
from warp.types import type_to_warp
from warp.types import type_typestr
from warp.types import types_equal
from warp.types import uint16
from warp.types import uint32
from warp.types import uint64 as t
from warp.types import uint64
from warp.types import uint8
from warp.types import vec2b
from warp.types import vec2d
from warp.types import vec2f as vec2
from warp.types import vec2f
from warp.types import vec2h
from warp.types import vec2i
from warp.types import vec2l
from warp.types import vec2s
from warp.types import vec2ub
from warp.types import vec2ui
from warp.types import vec2ul
from warp.types import vec2us
from warp.types import vec3b
from warp.types import vec3d
from warp.types import vec3f
from warp.types import vec3f as vec3
from warp.types import vec3h
from warp.types import vec3i
from warp.types import vec3l
from warp.types import vec3s
from warp.types import vec3ub
from warp.types import vec3ui
from warp.types import vec3ul
from warp.types import vec3us
from warp.types import vec4b
from warp.types import vec4d
from warp.types import vec4f as vec4
from warp.types import vec4f
from warp.types import vec4h
from warp.types import vec4i
from warp.types import vec4l
from warp.types import vec4s
from warp.types import vec4ub
from warp.types import vec4ui
from warp.types import vec4ul
from warp.types import vec4us
from warp.types import vector
from warp.types import void
import zlib as zlib
__all__: list[str] = ['ARRAY_MAX_DIMS', 'ARRAY_TYPE_FABRIC', 'ARRAY_TYPE_FABRIC_INDEXED', 'ARRAY_TYPE_INDEXED', 'ARRAY_TYPE_REGULAR', 'Any', 'Array', 'Bvh', 'BvhQuery', 'Cols', 'DType', 'Float', 'Generic', 'HashGrid', 'HashGridQuery', 'Int', 'LAUNCH_MAX_DIMS', 'Length', 'MarchingCubes', 'Matrix', 'Mesh', 'MeshQueryAABB', 'MeshQueryPoint', 'MeshQueryRay', 'NamedTuple', 'Quaternion', 'Reference', 'Rows', 'SUPPORTED_ATOMIC_TYPES', 'Scalar', 'Shape', 'T', 'Tile', 'Transformation', 'TypeVar', 'Var', 'Vector', 'Volume', 'add_builtin', 'address_value_func', 'adj_batched_matmul', 'adj_matmul', 'array', 'array1d', 'array2d', 'array3d', 'array4d', 'array_ctype_from_interface', 'array_dispatch_func', 'array_store_value_func', 'array_t', 'array_type', 'array_type_id', 'array_types', 'array_value_func', 'atomic_op_constraint', 'atomic_op_dispatch_func', 'batched_matmul', 'bool', 'builtins', 'bvh_constructor_values', 'check_array_shape', 'check_index_array', 'check_volume_value_grad_compatibility', 'constant', 'create_atomic_op_value_func', 'ctypes', 'cusolver_diag_map', 'cusolver_fill_mode_map', 'cusolver_function_map', 'cusolver_side_map', 'cusolver_type_map', 'determinant_value_func', 'diag_value_func', 'dtype_from_numpy', 'dtype_to_numpy', 'eig3_value_func', 'expect_eq_value_func', 'expect_near_constraint', 'extract_tuple', 'extract_value_func', 'fabricarray', 'float16', 'float32', 'float64', 'float_base', 'float_infer_type', 'float_sametypes_value_func', 'float_to_half_bits', 'float_types', 'from_ipc_handle', 'from_ptr', 'functools', 'generic_types', 'get_arg_value', 'get_args', 'get_diag_value_func', 'get_origin', 'get_signature', 'get_type_code', 'half_bits_to_float', 'hidden', 'identity_dispatch_func', 'identity_value_func', 'indexedarray', 'indexedarray1d', 'indexedarray2d', 'indexedarray3d', 'indexedarray4d', 'indexedarray_t', 'indexedfabricarray', 'infer_argument_types', 'inspect', 'int16', 'int32', 'int64', 'int8', 'int_base', 'int_types', 'inverse_value_func', 'is_array', 'is_float', 'is_generic_signature', 'is_int', 'is_tile', 'is_tuple', 'is_value', 'launch_bounds_t', 'lerp_constraint', 'lerp_create_value_func', 'load_dispatch_func', 'mat22', 'mat22d', 'mat22f', 'mat22h', 'mat33', 'mat33d', 'mat33f', 'mat33h', 'mat44', 'mat44d', 'mat44f', 'mat44h', 'math', 'matmat_mul_constraint', 'matmat_mul_value_func', 'matmul', 'matrix', 'matrix_assign_value_func', 'matrix_dispatch_func', 'matrix_from_vecs_create_value_func', 'matrix_from_vecs_dispatch_func', 'matrix_from_vecs_initializer_list_func', 'matrix_index_row_value_func', 'matrix_index_value_func', 'matrix_initializer_list_func', 'matrix_transform_dispatch_func', 'matrix_transform_value_func', 'matrix_value_func', 'matrix_vector_sametype', 'matvec_mul_constraint', 'matvec_mul_value_func', 'mul_vecmat_constraint', 'mul_vecmat_value_func', 'non_atomic_types', 'noncontiguous_array_base', 'np', 'np_dtype_compatible_sets', 'np_dtype_is_compatible', 'np_dtype_to_warp_type', 'npt', 'outer_value_func', 'printf_dispatch_func', 'printf_value_func', 'qr3_value_func', 'quat', 'quat_identity_dispatch_func', 'quat_identity_value_func', 'quat_to_axis_angle_value_func', 'quatd', 'quaternion', 'quaternion_dispatch_func', 'quaternion_value_func', 'quatf', 'quath', 'range_t', 'safe_len', 'sametypes', 'sametypes_create_value_func', 'scalar_and_bool_types', 'scalar_base', 'scalar_infer_type', 'scalar_mul_create_value_func', 'scalar_sametypes_value_func', 'scalar_short_name', 'scalar_types', 'scalar_types_all', 'scalars_equal', 'select_dispatch_func', 'seq_check_equal', 'seq_match_ellipsis', 'shape_t', 'simple_type_codes', 'spatial_matrix', 'spatial_matrixd', 'spatial_matrixf', 'spatial_matrixh', 'spatial_vector', 'spatial_vector_dispatch_func', 'spatial_vector_value_func', 'spatial_vectord', 'spatial_vectorf', 'spatial_vectorh', 'static', 'static_len_value_func', 'store_dispatch_func', 'store_value_func', 'strides_from_shape', 'strip_reference', 'struct', 'svd2_value_func', 'svd3_value_func', 't', 'tile', 'tile_arange_dispatch_func', 'tile_arange_value_func', 'tile_argmax_value_func', 'tile_argmin_value_func', 'tile_assign_dispatch_func', 'tile_assign_value_func', 'tile_astype_dispatch_func', 'tile_astype_value_func', 'tile_atomic_add_dispatch_func', 'tile_atomic_add_value_func', 'tile_binary_map_value_func', 'tile_broadcast_dispatch_func', 'tile_broadcast_value_func', 'tile_cholesky_generic_lto_dispatch_func', 'tile_cholesky_generic_value_func', 'tile_cholesky_solve_generic_lto_dispatch_func', 'tile_cholesky_solve_generic_value_func', 'tile_diag_add_lto_dispatch_func', 'tile_diag_add_value_func', 'tile_dispatch_func', 'tile_extract_value_func', 'tile_fft_generic_lto_dispatch_func', 'tile_fft_generic_value_func', 'tile_inplace_dispatch_func', 'tile_inplace_value_func', 'tile_load_tuple_dispatch_func', 'tile_load_tuple_value_func', 'tile_lower_solve_generic_lto_dispatch_func', 'tile_lower_solve_generic_value_func', 'tile_matmul_lto_dispatch_func', 'tile_matmul_out_value_func', 'tile_matmul_value_func', 'tile_max_value_func', 'tile_min_value_func', 'tile_ones_dispatch_func', 'tile_ones_value_func', 'tile_reduce_dispatch_func', 'tile_reduce_value_func', 'tile_reshape_dispatch_func', 'tile_reshape_value_func', 'tile_scalar_mul_value_func', 'tile_scan_exclusive_dispatch_func', 'tile_scan_exclusive_value_func', 'tile_scan_inclusive_dispatch_func', 'tile_scan_inclusive_value_func', 'tile_sort_value_func', 'tile_squeeze_dispatch_func', 'tile_squeeze_value_func', 'tile_store_dispatch_func', 'tile_store_value_func', 'tile_sum_value_func', 'tile_transpose_value_func', 'tile_unary_map_value_func', 'tile_unary_value_func', 'tile_upper_solve_generic_lto_dispatch_func', 'tile_upper_solve_generic_value_func', 'tile_value_func', 'tile_view_dispatch_func', 'tile_view_value_func', 'tile_zeros_dispatch_func', 'tile_zeros_value_func', 'trace_value_func', 'transform', 'transform_identity_dispatch_func', 'transform_identity_value_func', 'transformation', 'transformation_dispatch_func', 'transformation_pq_value_func', 'transformation_value_func', 'transformd', 'transformf', 'transformh', 'tuple_dispatch_func', 'tuple_extract_dispatch_func', 'tuple_extract_value_func', 'tuple_t', 'tuple_value_func', 'type_ctype', 'type_is_float', 'type_is_generic', 'type_is_generic_scalar', 'type_is_int', 'type_is_matrix', 'type_is_quaternion', 'type_is_transformation', 'type_is_value', 'type_is_vector', 'type_length', 'type_matches_template', 'type_repr', 'type_scalar_type', 'type_size', 'type_size_in_bytes', 'type_to_warp', 'type_typestr', 'types_equal', 'u', 'uint16', 'uint32', 'uint64', 'uint8', 'untile_value_func', 'value_types', 'vec2', 'vec2b', 'vec2d', 'vec2f', 'vec2h', 'vec2i', 'vec2l', 'vec2s', 'vec2ub', 'vec2ui', 'vec2ul', 'vec2us', 'vec3', 'vec3b', 'vec3d', 'vec3f', 'vec3h', 'vec3i', 'vec3l', 'vec3s', 'vec3ub', 'vec3ui', 'vec3ul', 'vec3us', 'vec4', 'vec4b', 'vec4d', 'vec4f', 'vec4h', 'vec4i', 'vec4l', 'vec4s', 'vec4ub', 'vec4ui', 'vec4ul', 'vec4us', 'vector', 'vector_assign_value_func', 'vector_dispatch_func', 'vector_index_dispatch_func', 'vector_index_value_func', 'vector_types', 'vector_value_func', 'view_value_func', 'void', 'volume_dispatch_func', 'volume_lookup_dispatch_func', 'volume_lookup_value_func', 'volume_sample_grad_dispatch_func', 'volume_sample_grad_index_value_func', 'volume_sample_grad_value_func', 'volume_sample_index_value_func', 'volume_store_value_func', 'volume_value_func', 'warp', 'warp_type_to_np_dtype', 'zlib']
def _check_volume_type_is_supported(dtype):
    ...
def _is_volume_type_supported(dtype):
    ...
def address_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def array_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def array_store_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def array_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def atomic_op_constraint(arg_types: Mapping[str, typing.Any]):
    ...
def atomic_op_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def check_volume_value_grad_compatibility(dtype, grad_dtype):
    ...
def create_atomic_op_value_func(op: str):
    ...
def determinant_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def diag_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def eig3_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def expect_eq_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def expect_near_constraint(arg_types: Mapping[str, type]):
    ...
def extract_tuple(arg, as_constant = False):
    ...
def extract_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def float_infer_type(arg_types: Mapping[str, type]):
    ...
def float_sametypes_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def get_diag_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def identity_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def identity_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def inverse_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def lerp_constraint(arg_types: Mapping[str, type]):
    ...
def lerp_create_value_func(default):
    ...
def load_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def matmat_mul_constraint(arg_types: Mapping[str, type]):
    ...
def matmat_mul_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def matrix_assign_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def matrix_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def matrix_from_vecs_create_value_func(cols: bool):
    ...
def matrix_from_vecs_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def matrix_from_vecs_initializer_list_func(args, return_type):
    ...
def matrix_index_row_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def matrix_index_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def matrix_initializer_list_func(args, return_type):
    ...
def matrix_transform_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def matrix_transform_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def matrix_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def matrix_vector_sametype(arg_types: Mapping[str, typing.Any]):
    ...
def matvec_mul_constraint(arg_types: Mapping[str, type]):
    ...
def matvec_mul_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def mul_vecmat_constraint(arg_types: Mapping[str, type]):
    ...
def mul_vecmat_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def outer_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def printf_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def printf_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def qr3_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def quat_identity_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def quat_identity_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def quat_to_axis_angle_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def quaternion_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def quaternion_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def sametypes(arg_types: Mapping[str, typing.Any]):
    ...
def sametypes_create_value_func(default: TypeVar):
    ...
def scalar_infer_type(arg_types: Mapping[str, type] | tuple[type, ...] | None):
    ...
def scalar_mul_create_value_func(default):
    ...
def scalar_sametypes_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def select_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def seq_check_equal(seq_1, seq_2):
    ...
def spatial_vector_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def spatial_vector_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def static(expr):
    """
    
        Evaluates a static expression and replaces the expression with its result.
    
        Args:
            expr: A Python expression to evaluate. Must return a non-null value which must be either a Warp function, a string, or a type that is supported inside Warp kernels and functions (excluding Warp arrays since they cannot be created in a Warp kernel at the moment).
    
        Note:
            The inner expression must only reference variables that are available from the current scope where the Warp kernel or function containing the expression is defined,
            which includes constant variables and variables captured in the current closure in which the function or kernel is implemented.
        
    """
def static_len_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def store_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def store_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def svd2_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def svd3_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def tile_arange_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_arange_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def tile_argmax_value_func(arg_types, arg_values):
    ...
def tile_argmin_value_func(arg_types, arg_values):
    ...
def tile_assign_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tile_assign_value_func(arg_types, arg_values):
    ...
def tile_astype_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_astype_value_func(arg_types, arg_values):
    ...
def tile_atomic_add_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tile_atomic_add_value_func(arg_types, arg_values):
    ...
def tile_binary_map_value_func(arg_types, arg_values):
    ...
def tile_broadcast_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_broadcast_value_func(arg_types, arg_values):
    ...
def tile_cholesky_generic_lto_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, return_values: list[Var], arg_values: Mapping[str, Var], options: Mapping[str, typing.Any], builder: warp.context.ModuleBuilder):
    ...
def tile_cholesky_generic_value_func(arg_types, arg_values):
    ...
def tile_cholesky_solve_generic_lto_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, return_values: list[Var], arg_values: Mapping[str, Var], options: Mapping[str, typing.Any], builder: warp.context.ModuleBuilder):
    ...
def tile_cholesky_solve_generic_value_func(arg_types, arg_values):
    ...
def tile_diag_add_lto_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, return_values: list[Var], arg_values: Mapping[str, Var], options: Mapping[str, typing.Any], builder: warp.context.ModuleBuilder):
    ...
def tile_diag_add_value_func(arg_types, arg_values):
    ...
def tile_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_extract_value_func(arg_types, arg_values):
    ...
def tile_fft_generic_lto_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, return_values: list[Var], arg_values: Mapping[str, Var], options: Mapping[str, typing.Any], builder: warp.context.ModuleBuilder, direction: str | None = None):
    ...
def tile_fft_generic_value_func(arg_types, arg_values):
    ...
def tile_inplace_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tile_inplace_value_func(arg_types, arg_values):
    ...
def tile_load_tuple_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tile_load_tuple_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def tile_lower_solve_generic_lto_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, return_values: list[Var], arg_values: Mapping[str, Var], options: Mapping[str, typing.Any], builder: warp.context.ModuleBuilder):
    ...
def tile_lower_solve_generic_value_func(arg_types, arg_values):
    ...
def tile_matmul_lto_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, return_values: list[Var], arg_values: Mapping[str, Var], options: Mapping[str, typing.Any], builder: warp.context.ModuleBuilder):
    ...
def tile_matmul_out_value_func(arg_types, arg_values):
    ...
def tile_matmul_value_func(arg_types, arg_values):
    ...
def tile_max_value_func(arg_types, arg_values):
    ...
def tile_min_value_func(arg_types, arg_values):
    ...
def tile_ones_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_ones_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def tile_reduce_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tile_reduce_value_func(arg_types, arg_values):
    ...
def tile_reshape_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_reshape_value_func(arg_types, arg_values):
    ...
def tile_scalar_mul_value_func(arg_types, arg_values):
    ...
def tile_scan_exclusive_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tile_scan_exclusive_value_func(arg_types, arg_values):
    ...
def tile_scan_inclusive_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tile_scan_inclusive_value_func(arg_types, arg_values):
    ...
def tile_sort_value_func(arg_types, arg_values):
    ...
def tile_squeeze_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_squeeze_value_func(arg_types, arg_values):
    ...
def tile_store_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tile_store_value_func(arg_types, arg_values):
    ...
def tile_sum_value_func(arg_types, arg_values):
    ...
def tile_transpose_value_func(arg_types, arg_values):
    ...
def tile_unary_map_value_func(arg_types, arg_values):
    ...
def tile_unary_value_func(arg_types, arg_values):
    ...
def tile_upper_solve_generic_lto_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, return_values: list[Var], arg_values: Mapping[str, Var], options: Mapping[str, typing.Any], builder: warp.context.ModuleBuilder):
    ...
def tile_upper_solve_generic_value_func(arg_types, arg_values):
    ...
def tile_value_func(arg_types, arg_values):
    ...
def tile_view_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_view_value_func(arg_types, arg_values):
    ...
def tile_zeros_dispatch_func(arg_types: Mapping[str, type], return_type: typing.Any, arg_values: Mapping[str, Var]):
    ...
def tile_zeros_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def trace_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def transform_identity_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def transform_identity_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def transformation_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def transformation_pq_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def transformation_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def tuple_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tuple_extract_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def tuple_extract_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def tuple_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def untile_value_func(arg_types, arg_values):
    ...
def vector_assign_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def vector_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def vector_index_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def vector_index_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def vector_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def view_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def volume_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def volume_lookup_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def volume_lookup_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def volume_sample_grad_dispatch_func(input_types: Mapping[str, type], return_type: typing.Any, args: Mapping[str, Var]):
    ...
def volume_sample_grad_index_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def volume_sample_grad_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def volume_sample_index_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def volume_store_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
def volume_value_func(arg_types: Mapping[str, type], arg_values: Mapping[str, typing.Any]):
    ...
ARRAY_MAX_DIMS: int = 4
ARRAY_TYPE_FABRIC: int = 2
ARRAY_TYPE_FABRIC_INDEXED: int = 3
ARRAY_TYPE_INDEXED: int = 1
ARRAY_TYPE_REGULAR: int = 0
Cols: typing.TypeVar  # value = ~Cols
DType: typing.TypeVar  # value = ~DType
Float: typing.TypeVar  # value = ~Float
Int: typing.TypeVar  # value = ~Int
LAUNCH_MAX_DIMS: int = 4
Length: typing.TypeVar  # value = ~Length
Rows: typing.TypeVar  # value = ~Rows
SUPPORTED_ATOMIC_TYPES: tuple = (warp.types.int32, warp.types.int64, warp.types.uint32, warp.types.uint64, warp.types.float32, warp.types.float64)
Scalar: typing.TypeVar  # value = ~Scalar
Shape: typing.TypeVar  # value = ~Shape
T: typing.TypeVar  # value = ~T
_volume_supported_value_types: set = {warp.types.float64, warp.types.vec3d, warp.types.int64, warp.types.int32, warp.types.vec4f, warp.types.vec4d, warp.types.float32, warp.types.uint32, warp.types.vec3f}
array_types: tuple = (warp.types.array, warp.types.indexedarray, warp.fabric.fabricarray, warp.fabric.indexedfabricarray)
bvh_constructor_values: dict = {'sah': 0, 'median': 1, 'lbvh': 2}
cusolver_diag_map: dict = {'-': -1, 'unit': 0, 'nounit': 1}
cusolver_fill_mode_map: dict = {'upper': 0, 'lower': 1}
cusolver_function_map: dict = {'getrf': 0, 'getrf_no_pivot': 1, 'potrf': 2, 'potrs': 3, 'trsm': 4}
cusolver_side_map: dict = {'-': -1, 'left': 0, 'right': 1}
cusolver_type_map: dict = {warp.types.float32: ('wp::float32', 5), warp.types.float64: ('wp::float64', 6)}
float_types: tuple = (warp.types.float16, warp.types.float32, warp.types.float64)
generic_types: tuple  # value = (typing.Any, ~Scalar, ~Float, ~Int)
hidden: bool = False
int_types: tuple = (warp.types.int8, warp.types.uint8, warp.types.int16, warp.types.uint16, warp.types.int32, warp.types.uint32, warp.types.int64, warp.types.uint64)
non_atomic_types: tuple = (warp.types.int8, warp.types.uint8, warp.types.int16, warp.types.uint16, warp.types.int64)
np_dtype_compatible_sets: dict  # value = {dtype('bool'): {warp.types.int8, warp.types.uint8, warp.types.bool}, dtype('int8'): {warp.types.int8, warp.types.uint8, warp.types.bool}, dtype('uint8'): {warp.types.int8, warp.types.uint8, warp.types.bool}, dtype('int16'): {warp.types.uint16, warp.types.int16}, dtype('uint16'): {warp.types.uint16, warp.types.int16}, dtype('int32'): {warp.types.int32, warp.types.uint32}, dtype('int64'): {warp.types.uint64, warp.types.int64}, dtype('uint32'): {warp.types.int32, warp.types.uint32}, dtype('uint64'): {warp.types.uint64, warp.types.int64}, dtype('float16'): {warp.types.float16}, dtype('float32'): {warp.types.float32}, dtype('float64'): {warp.types.float64}}
np_dtype_to_warp_type: dict  # value = {numpy.bool_: warp.types.bool, numpy.int8: warp.types.int8, numpy.uint8: warp.types.uint8, numpy.int16: warp.types.int16, numpy.uint16: warp.types.uint16, numpy.int32: warp.types.int32, numpy.int64: warp.types.int64, numpy.uint32: warp.types.uint32, numpy.uint64: warp.types.uint64, numpy.float16: warp.types.float16, numpy.float32: warp.types.float32, numpy.float64: warp.types.float64, dtype('bool'): warp.types.bool, dtype('int8'): warp.types.int8, dtype('uint8'): warp.types.uint8, dtype('int16'): warp.types.int16, dtype('uint16'): warp.types.uint16, dtype('int32'): warp.types.int32, dtype('int64'): warp.types.int64, dtype('uint32'): warp.types.uint32, dtype('uint64'): warp.types.uint64, dtype('float16'): warp.types.float16, dtype('float32'): warp.types.float32, dtype('float64'): warp.types.float64}
scalar_and_bool_types: tuple = (warp.types.int8, warp.types.uint8, warp.types.int16, warp.types.uint16, warp.types.int32, warp.types.uint32, warp.types.int64, warp.types.uint64, warp.types.float16, warp.types.float32, warp.types.float64, warp.types.bool)
scalar_types: tuple = (warp.types.int8, warp.types.uint8, warp.types.int16, warp.types.uint16, warp.types.int32, warp.types.uint32, warp.types.int64, warp.types.uint64, warp.types.float16, warp.types.float32, warp.types.float64)
scalar_types_all: list = [warp.types.int8, warp.types.uint8, warp.types.int16, warp.types.uint16, warp.types.int32, warp.types.uint32, warp.types.int64, warp.types.uint64, warp.types.float16, warp.types.float32, warp.types.float64, warp.types.bool, int, float]
simple_type_codes: dict = {int: 'i4', float: 'f4', bool: 'b', warp.types.bool: 'b', str: 'str', warp.types.int8: 'i1', warp.types.int16: 'i2', warp.types.int32: 'i4', warp.types.int64: 'i8', warp.types.uint8: 'u1', warp.types.uint16: 'u2', warp.types.uint32: 'u4', warp.types.uint64: 'u8', warp.types.float16: 'f2', warp.types.float32: 'f4', warp.types.float64: 'f8', warp.types.shape_t: 'sh', warp.types.range_t: 'rg', warp.types.launch_bounds_t: 'lb', warp.types.HashGridQuery: 'hgq', warp.types.MeshQueryAABB: 'mqa', warp.types.MeshQueryPoint: 'mqp', warp.types.MeshQueryRay: 'mqr', warp.types.BvhQuery: 'bvhq'}
value_types: tuple = (int, float, bool, warp.types.int8, warp.types.uint8, warp.types.int16, warp.types.uint16, warp.types.int32, warp.types.uint32, warp.types.int64, warp.types.uint64, warp.types.float16, warp.types.float32, warp.types.float64, warp.types.bool)
vector_types: tuple = (warp.types.vec2b, warp.types.vec2ub, warp.types.vec2s, warp.types.vec2us, warp.types.vec2i, warp.types.vec2ui, warp.types.vec2l, warp.types.vec2ul, warp.types.vec2h, warp.types.vec2f, warp.types.vec2d, warp.types.vec3b, warp.types.vec3ub, warp.types.vec3s, warp.types.vec3us, warp.types.vec3i, warp.types.vec3ui, warp.types.vec3l, warp.types.vec3ul, warp.types.vec3h, warp.types.vec3f, warp.types.vec3d, warp.types.vec4b, warp.types.vec4ub, warp.types.vec4s, warp.types.vec4us, warp.types.vec4i, warp.types.vec4ui, warp.types.vec4l, warp.types.vec4ul, warp.types.vec4h, warp.types.vec4f, warp.types.vec4d, warp.types.mat22h, warp.types.mat22f, warp.types.mat22d, warp.types.mat33h, warp.types.mat33f, warp.types.mat33d, warp.types.mat44h, warp.types.mat44f, warp.types.mat44d, warp.types.quath, warp.types.quatf, warp.types.quatd, warp.types.transformh, warp.types.transformf, warp.types.transformd, warp.types.spatial_vectorh, warp.types.spatial_vectorf, warp.types.spatial_vectord, warp.types.spatial_matrixh, warp.types.spatial_matrixf, warp.types.spatial_matrixd)
warp_type_to_np_dtype: dict = {warp.types.bool: numpy.bool_, warp.types.int8: numpy.int8, warp.types.int16: numpy.int16, warp.types.int32: numpy.int32, warp.types.int64: numpy.int64, warp.types.uint8: numpy.uint8, warp.types.uint16: numpy.uint16, warp.types.uint32: numpy.uint32, warp.types.uint64: numpy.uint64, warp.types.float16: numpy.float16, warp.types.float32: numpy.float32, warp.types.float64: numpy.float64}
