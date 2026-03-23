from __future__ import annotations
import numpy as np
import typing
import warp as wp
import warp.codegen
import warp.context
from warp.sim.collide import TriMeshCollisionDetector
import warp.sim.integrator
from warp.sim.integrator import Integrator
import warp.sim.model
from warp.sim.model import Control
from warp.sim.model import Model
from warp.sim.model import State
import warp.types
from warp.types import float32
from warp.types import matrix
__all__: list[str] = ['Control', 'ForceElementAdjacencyInfo', 'Integrator', 'Model', 'ModelShapeMaterials', 'PARTICLE_FLAG_ACTIVE', 'State', 'TriMeshCollisionDetector', 'TriMeshCollisionInfo', 'VBDIntegrator', 'VBD_DEBUG_PRINTING_OPTIONS', 'VBD_accumulate_contact_force_and_hessian', 'VBD_accumulate_contact_force_and_hessian_no_self_contact', 'VBD_copy_particle_positions_back', 'VBD_solve_trimesh_no_self_contact', 'VBD_solve_trimesh_with_self_contact_penetration_free', 'apply_conservative_bound_truncation', 'assemble_membrane_hessian', 'build_orthonormal_basis', 'calculate_triangle_deformation_gradient', 'compute_friction', 'compute_particle_conservative_bound', 'convert_body_particle_contact_data_kernel', 'damp_collision', 'evaluate_body_particle_contact', 'evaluate_dihedral_angle_based_bending_force_hessian', 'evaluate_edge_edge_contact', 'evaluate_edge_edge_contact_2_vertices', 'evaluate_ground_contact_force_hessian', 'evaluate_self_contact_force_norm', 'evaluate_stvk_force_hessian', 'evaluate_vertex_triangle_collision_force_hessian', 'evaluate_vertex_triangle_collision_force_hessian_4_vertices', 'float32', 'forward_step', 'forward_step_penetration_free', 'get_vertex_adjacent_edge_id_order', 'get_vertex_adjacent_face_id_order', 'get_vertex_num_adjacent_edges', 'get_vertex_num_adjacent_faces', 'green_strain', 'mat32', 'mat43', 'mat66', 'mat_vec_cross', 'mat_vec_cross_from_3_basis', 'matrix', 'np', 'triangle_closest_point', 'update_velocity', 'validate_conservative_bound', 'wp']
class VBDIntegrator(warp.sim.integrator.Integrator):
    """
    An implicit integrator using Vertex Block Descent (VBD) for cloth simulation.
    
        References:
            - Anka He Chen, Ziheng Liu, Yin Yang, and Cem Yuksel. 2024. Vertex Block Descent. ACM Trans. Graph. 43, 4, Article 116 (July 2024), 16 pages. https://doi.org/10.1145/3658179
    
        Note that VBDIntegrator's constructor requires a :class:`Model` object as input, so that it can do some precomputation and preallocate the space.
        After construction, you must provide the same :class:`Model` object that you used that was used during construction.
        Currently, you must manually provide particle coloring and assign it to `model.particle_color_groups` to make VBD work.
    
        VBDIntegrator.simulate accepts three arguments: class:`Model`, :class:`State`, and :class:`Control` (optional) objects, this time-integrator
        may be used to advance the simulation state forward in time.
    
        Example
        -------
    
        .. code-block:: python
    
            model.particle_color_groups = # load or generate particle coloring
            integrator = wp.VBDIntegrator(model)
    
            # simulation loop
            for i in range(100):
                state = integrator.simulate(model, state_in, state_out, dt, control)
    
        
    """
    count_num_adjacent_edges: typing.ClassVar[warp.context.Kernel]  # value = <warp.context.Kernel object>
    count_num_adjacent_faces: typing.ClassVar[warp.context.Kernel]  # value = <warp.context.Kernel object>
    fill_adjacent_edges: typing.ClassVar[warp.context.Kernel]  # value = <warp.context.Kernel object>
    fill_adjacent_faces: typing.ClassVar[warp.context.Kernel]  # value = <warp.context.Kernel object>
    def __init__(self, model: warp.sim.model.Model, iterations = 10, handle_self_contact = False, penetration_free_conservative_bound_relaxation = 0.42, friction_epsilon = 0.01, body_particle_contact_buffer_pre_alloc = 4, vertex_collision_buffer_pre_alloc = 32, edge_collision_buffer_pre_alloc = 64, triangle_collision_buffer_pre_alloc = 32, edge_edge_parallel_epsilon = 1e-05):
        ...
    def collision_detection_penetration_free(self, current_state, dt):
        ...
    def compute_force_element_adjacency(self, model):
        ...
    def rebuild_bvh(self, state: warp.sim.model.State):
        """
        This function will rebuild the BVHs used for detecting self-contacts using the input `state`.
        
                When the simulated object deforms significantly, simply refitting the BVH can lead to deterioration of the BVH's
                quality. In these cases, rebuilding the entire tree is necessary to achieve better querying efficiency.
        
                Args:
                    state (wp.sim.State):  The state whose particle positions (:attr:`State.particle_q`) will be used for rebuilding the BVHs.
                
        """
    def simulate(self, model: warp.sim.model.Model, state_in: warp.sim.model.State, state_out: warp.sim.model.State, dt: float, control: warp.sim.model.Control = None):
        ...
    def simulate_one_step_no_self_contact(self, model: warp.sim.model.Model, state_in: warp.sim.model.State, state_out: warp.sim.model.State, dt: float, control: warp.sim.model.Control = None):
        ...
    def simulate_one_step_with_collisions_penetration_free(self, model: warp.sim.model.Model, state_in: warp.sim.model.State, state_out: warp.sim.model.State, dt: float, control: warp.sim.model.Control = None):
        ...
class mat32(warp.types.matrix.<locals>.mat_t):
    pass
class mat43(warp.types.matrix.<locals>.mat_t):
    pass
class mat66(warp.types.matrix.<locals>.mat_t):
    pass
ForceElementAdjacencyInfo: warp.codegen.Struct  # value = <warp.codegen.Struct object>
ModelShapeMaterials: warp.codegen.Struct  # value = <warp.codegen.Struct object>
PARTICLE_FLAG_ACTIVE: warp.types.uint32  # value = <warp.types.uint32 object>
TriMeshCollisionInfo: warp.codegen.Struct  # value = <warp.codegen.Struct object>
VBD_DEBUG_PRINTING_OPTIONS: dict = {}
VBD_accumulate_contact_force_and_hessian: warp.context.Kernel  # value = <warp.context.Kernel object>
VBD_accumulate_contact_force_and_hessian_no_self_contact: warp.context.Kernel  # value = <warp.context.Kernel object>
VBD_copy_particle_positions_back: warp.context.Kernel  # value = <warp.context.Kernel object>
VBD_solve_trimesh_no_self_contact: warp.context.Kernel  # value = <warp.context.Kernel object>
VBD_solve_trimesh_with_self_contact_penetration_free: warp.context.Kernel  # value = <warp.context.Kernel object>
_test_compute_force_element_adjacency: warp.context.Kernel  # value = <warp.context.Kernel object>
apply_conservative_bound_truncation: warp.context.Function  # value = <Function apply_conservative_bound_truncation(v_index: int32, pos_new: vec3f, pos_prev_collision_detection: array(ndim=1, dtype=vec3f), particle_conservative_bounds: array(ndim=1, dtype=float32))>
assemble_membrane_hessian: warp.context.Function  # value = <Function assemble_membrane_hessian(h: matrix(shape=(6, 6), dtype=float32), m1: float, m2: float)>
build_orthonormal_basis: warp.context.Function  # value = <Function build_orthonormal_basis(n: vec3f)>
calculate_triangle_deformation_gradient: warp.context.Function  # value = <Function calculate_triangle_deformation_gradient(face: int, tri_indices: array(ndim=2, dtype=int32), pos: array(ndim=1, dtype=vec3f), tri_pose: mat22(f))>
compute_friction: warp.context.Function  # value = <Function compute_friction(mu: float, normal_contact_force: float, T: mat32(f), u: vec2f, eps_u: float)>
compute_particle_conservative_bound: warp.context.Kernel  # value = <warp.context.Kernel object>
convert_body_particle_contact_data_kernel: warp.context.Kernel  # value = <warp.context.Kernel object>
damp_collision: warp.context.Function  # value = <Function damp_collision(displacement: vec3f, collision_normal: vec3f, collision_hessian: mat33(f), collision_damping: float, dt: float)>
evaluate_body_particle_contact: warp.context.Function  # value = <Function evaluate_body_particle_contact(particle_index: int, particle_pos: vec3f, particle_prev_pos: vec3f, contact_index: int, soft_contact_ke: float, soft_contact_kd: float, friction_mu: float, friction_epsilon: float, particle_radius: array(ndim=1, dtype=float32), shape_materials: warp.sim.model.ModelShapeMaterials, shape_body: array(ndim=1, dtype=int32), body_q: array(ndim=1, dtype=transformf), body_qd: array(ndim=1, dtype=vector(length=6, dtype=float32)), body_com: array(ndim=1, dtype=vec3f), contact_shape: array(ndim=1, dtype=int32), contact_body_pos: array(ndim=1, dtype=vec3f), contact_body_vel: array(ndim=1, dtype=vec3f), contact_normal: array(ndim=1, dtype=vec3f), dt: float)>
evaluate_dihedral_angle_based_bending_force_hessian: warp.context.Function  # value = <Function evaluate_dihedral_angle_based_bending_force_hessian(bending_index: int, v_order: int, pos: array(ndim=1, dtype=vec3f), pos_prev: array(ndim=1, dtype=vec3f), edge_indices: array(ndim=2, dtype=int32), edge_rest_angle: array(ndim=1, dtype=float32), edge_rest_length: array(ndim=1, dtype=float32), stiffness: float, damping: float, dt: float)>
evaluate_edge_edge_contact: warp.context.Function  # value = <Function evaluate_edge_edge_contact(v: int, v_order: int, e1: int, e2: int, pos: array(ndim=1, dtype=vec3f), pos_prev: array(ndim=1, dtype=vec3f), edge_indices: array(ndim=2, dtype=int32), collision_radius: float, collision_stiffness: float, collision_damping: float, friction_coefficient: float, friction_epsilon: float, dt: float, edge_edge_parallel_epsilon: float)>
evaluate_edge_edge_contact_2_vertices: warp.context.Function  # value = <Function evaluate_edge_edge_contact_2_vertices(e1: int, e2: int, pos: array(ndim=1, dtype=vec3f), pos_prev: array(ndim=1, dtype=vec3f), edge_indices: array(ndim=2, dtype=int32), collision_radius: float, collision_stiffness: float, collision_damping: float, friction_coefficient: float, friction_epsilon: float, dt: float, edge_edge_parallel_epsilon: float)>
evaluate_ground_contact_force_hessian: warp.context.Function  # value = <Function evaluate_ground_contact_force_hessian(particle_pos: vec3f, particle_prev_pos: vec3f, particle_radius: float, ground_normal: vec3f, ground_level: float, soft_contact_ke: float, soft_contact_kd: float, friction_mu: float, friction_epsilon: float, dt: float)>
evaluate_self_contact_force_norm: warp.context.Function  # value = <Function evaluate_self_contact_force_norm(dis: float, collision_radius: float, k: float)>
evaluate_stvk_force_hessian: warp.context.Function  # value = <Function evaluate_stvk_force_hessian(face: int, v_order: int, pos: array(ndim=1, dtype=vec3f), tri_indices: array(ndim=2, dtype=int32), tri_pose: mat22(f), area: float, mu: float, lmbd: float, damping: float)>
evaluate_vertex_triangle_collision_force_hessian: warp.context.Function  # value = <Function evaluate_vertex_triangle_collision_force_hessian(v: int, v_order: int, tri: int, pos: array(ndim=1, dtype=vec3f), pos_prev: array(ndim=1, dtype=vec3f), tri_indices: array(ndim=2, dtype=int32), collision_radius: float, collision_stiffness: float, collision_damping: float, friction_coefficient: float, friction_epsilon: float, dt: float)>
evaluate_vertex_triangle_collision_force_hessian_4_vertices: warp.context.Function  # value = <Function evaluate_vertex_triangle_collision_force_hessian_4_vertices(v: int, tri: int, pos: array(ndim=1, dtype=vec3f), pos_prev: array(ndim=1, dtype=vec3f), tri_indices: array(ndim=2, dtype=int32), collision_radius: float, collision_stiffness: float, collision_damping: float, friction_coefficient: float, friction_epsilon: float, dt: float)>
forward_step: warp.context.Kernel  # value = <warp.context.Kernel object>
forward_step_penetration_free: warp.context.Kernel  # value = <warp.context.Kernel object>
get_vertex_adjacent_edge_id_order: warp.context.Function  # value = <Function get_vertex_adjacent_edge_id_order(adjacency: warp.sim.integrator_vbd.ForceElementAdjacencyInfo, vertex: int32, edge: int32)>
get_vertex_adjacent_face_id_order: warp.context.Function  # value = <Function get_vertex_adjacent_face_id_order(adjacency: warp.sim.integrator_vbd.ForceElementAdjacencyInfo, vertex: int32, face: int32)>
get_vertex_num_adjacent_edges: warp.context.Function  # value = <Function get_vertex_num_adjacent_edges(adjacency: warp.sim.integrator_vbd.ForceElementAdjacencyInfo, vertex: int32)>
get_vertex_num_adjacent_faces: warp.context.Function  # value = <Function get_vertex_num_adjacent_faces(adjacency: warp.sim.integrator_vbd.ForceElementAdjacencyInfo, vertex: int32)>
green_strain: warp.context.Function  # value = <Function green_strain(F: mat32(f))>
mat_vec_cross: warp.context.Function  # value = <Function mat_vec_cross(mat: mat33(f), a: vec3f)>
mat_vec_cross_from_3_basis: warp.context.Function  # value = <Function mat_vec_cross_from_3_basis(e1: vec3f, e2: vec3f, e3: vec3f, a: vec3f)>
triangle_closest_point: warp.context.Function  # value = <Function triangle_closest_point(a: vec3f, b: vec3f, c: vec3f, p: vec3f)>
update_velocity: warp.context.Kernel  # value = <warp.context.Kernel object>
validate_conservative_bound: warp.context.Kernel  # value = <warp.context.Kernel object>
