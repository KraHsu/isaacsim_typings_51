"""
This module defines the StageIconsExtension class to manage icon registration for primitives in the stage window.
"""
from __future__ import annotations
import carb as carb
import omni as omni
from pathlib import Path
import typing
__all__: list = list()
class StageIconsExtension(omni.ext._extensions.IExt):
    """
    This class extension adds icons for some primitive types in the state window.
    """
    _icons_registered: typing.ClassVar[list] = ['Specialized', 'NavPath', 'Inherited', 'Instance', 'PhysxPhysicsGearJoint', 'PhysicsRevoluteJoint', 'Listener', 'BasisCurves', 'OmniGeneralSensor', 'NavMeshVolume', 'Class', 'OmniLidar', 'Light', 'PhysicsDistanceJoint', 'BehaviorMotionAbility', 'PhysicsPrismaticJoint', 'Material', 'FlowEmitterPoint', 'FlowEmitterSphere', 'OmniJoint', 'SkelRoot', 'Reference', 'BehaviorScript', 'PhysicsFixedJoint', 'Payload', 'Camera', 'BehaviorMotionLibrary', 'PhysicsSphericalJoint', 'Prim', 'Face', 'FlowEmitterMesh', 'SkelJoint', 'FlowEmitterBox', 'FlowEmitterNanoVdb', 'Sound', 'PhysxPhysicsRackAndPinionJoint', 'Xform', 'PhysicsJoint', 'Scope', 'OmniUltrasonic', 'OmniRadar', 'Skeleton', 'FlowEmitterTexture', 'SkelAnimation', 'SkelAnimationAnnotation', 'Shader', 'GeomSubset']
    @staticmethod
    def get_registered_icons():
        """
        Returns the list of registered icons.
        
                Returns:
                    list: The list of registered icons or None if no icons have been registered.
        """
    def on_shutdown(self):
        """
        Extension shutdown callback function. This is called automatically when the Python side of this extension unloads.
        """
    def on_startup(self, ext_id):
        """
        Extension startup callback function. This is called automatically when the Python side of this extension loads.
        """
    def register_icons(self):
        """
        Registers icons based on the SVG files found in the icons directory.
        """
