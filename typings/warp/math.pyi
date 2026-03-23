from __future__ import annotations
from typing import Any
import warp as wp
import warp.context
__all__: list = ['norm_huber', 'norm_l1', 'norm_l2', 'norm_pseudo_huber', 'smooth_normalize', 'transform_compose', 'transform_decompose', 'transform_from_matrix', 'transform_to_matrix']
def create_transform_compose_func(dtype):
    ...
def create_transform_decompose_func(dtype):
    ...
def create_transform_from_matrix_func(dtype):
    ...
def create_transform_to_matrix_func(dtype):
    ...
norm_huber: warp.context.Function  # value = <Function norm_huber(v: typing.Any, delta: float)>
norm_l1: warp.context.Function  # value = <Function norm_l1(v: typing.Any)>
norm_l2: warp.context.Function  # value = <Function norm_l2(v: typing.Any)>
norm_pseudo_huber: warp.context.Function  # value = <Function norm_pseudo_huber(v: typing.Any, delta: float)>
smooth_normalize: warp.context.Function  # value = <Function smooth_normalize(v: typing.Any, delta: float)>
transform_compose: warp.context.Function  # value = <Function transform_compose(position: vec3f, rotation: quatf, scale: vec3f)>
transform_decompose: warp.context.Function  # value = <Function transform_decompose(m: mat44(f))>
transform_from_matrix: warp.context.Function  # value = <Function transform_from_matrix(mat: mat44(f))>
transform_to_matrix: warp.context.Function  # value = <Function transform_to_matrix(xform: transformf)>
