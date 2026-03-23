"""
Nonvisual materials implementation for RTX sensors.

This module provides functionality for applying and retrieving nonvisual material properties
used by RTX sensors like LiDAR and radar.

Based on documentation from omni.sensors.nv.material extension:
https://docs.isaacsim.omniverse.nvidia.com/4.5.0/sensors/omni_sensors_docs/materials_extension/materials_extension.html#current-materials
"""
from __future__ import annotations
import carb as carb
from pxr import Sdf
from pxr import Usd
import pxr.Usd
from pxr import UsdShade
__all__: list[str] = ['ATTRIBUTES', 'ATTR_ATTRIBUTE', 'ATTR_BASE', 'ATTR_COATING', 'ATTR_PREFIX', 'BASE_MATERIALS', 'COATINGS', 'GLASS_BASE', 'METALS_BASE', 'NONE_BASE', 'OTHER_BASE', 'POLYMERS_BASE', 'Sdf', 'Usd', 'UsdShade', 'apply_nonvisual_material', 'carb', 'decode_material_id', 'get_material_id']
def apply_nonvisual_material(prim: pxr.Usd.Prim, base: typing.Union[str, int], coating: typing.Union[str, int] = 'none', attribute: typing.Union[str, int] = 'none') -> bool:
    """
    Apply nonvisual material attributes to a USD material prim.
    
        This function applies nonvisual material properties (base, coating, attribute) to a USD
        material prim for use by RTX sensors. The material must be a valid material prim.
    
        Args:
            prim: USD prim that must be a material prim.
            base: Base material type, either string name or integer ID.
            coating: Coating type, either string name or integer ID.
            attribute: Material attribute, either string name or integer ID.
    
        Returns:
            True if the nonvisual material was successfully applied, False otherwise.
            Error messages are logged via carb.log_error for debugging.
    
        Example:
    
        .. code-block:: python
    
            >>> import omni.usd
            >>> from pxr import UsdShade
            >>> from isaacsim.sensors.rtx.nonvisual_materials import apply_nonvisual_material
            >>>
            >>> stage = omni.usd.get_context().get_stage()
            >>> material = UsdShade.Material.Define(stage, "/World/MyMaterial")
            >>> success = apply_nonvisual_material(
            ...     material.GetPrim(),
            ...     "aluminum",
            ...     "paint",
            ...     "emissive"
            ... )
            >>> success
            True
        
    """
def decode_material_id(material_id: int) -> tuple[str, str, str]:
    """
    Decode material ID back into base, coating, and attribute string names.
    
        This function takes a material ID (uint16) and decodes it back into the original
        base material, coating, and attribute string names based on the bit encoding:
        - Lower byte (bits 0-7): base material index
        - Upper byte bits 8-10 (lower 3 bits): coatings (values 0-7)
        - Upper byte bits 11-15 (upper 5 bits): attributes (values 0-31)
    
        Args:
            material_id: Material ID as computed by get_material_id function.
    
        Returns:
            Tuple containing (base_name, coating_name, attribute_name) as strings.
            Returns ("none", "none", "none") if any component cannot be decoded.
    
        Raises:
            ValueError: If material_id is negative or exceeds uint16 range.
    
        Example:
    
        .. code-block:: python
    
            >>> from isaacsim.sensors.rtx.nonvisual_materials import decode_material_id
            >>>
            >>> # Decode a material ID back to string names
            >>> base, coating, attribute = decode_material_id(2305)
            >>> base
            'aluminum'
            >>> coating
            'paint'
            >>> attribute
            'emissive'
        
    """
def get_material_id(prim: pxr.Usd.Prim) -> int:
    """
    Get material ID from nonvisual material attributes on a USD material prim.
    
        This function retrieves the nonvisual material attributes from a USD material prim
        and computes the material ID based on the base, coating, and attribute values.
        The material ID is a uint16 with bit encoding as follows:
        - Lower byte (bits 0-7): base material index
        - Upper byte bits 8-10 (lower 3 bits): coatings (values 0-7)
        - Upper byte bits 11-15 (upper 5 bits): attributes (values 0-31)
    
        Args:
            prim: USD prim that must be a material prim with nonvisual material attributes.
    
        Returns:
            Computed material ID as an integer. Returns 0 if attributes are not found.
    
        Note:
            Error messages are logged via carb.log_error for debugging.
            Returns 0 if attributes are not found or if prim is invalid.
    
        Example:
    
        .. code-block:: python
    
            >>> import omni.usd
            >>> from pxr import UsdShade
            >>> from isaacsim.sensors.rtx.nonvisual_materials import apply_nonvisual_material, get_material_id
            >>>
            >>> stage = omni.usd.get_context().get_stage()
            >>> material = UsdShade.Material.Define(stage, "/World/MyMaterial")
            >>> apply_nonvisual_material(material.GetPrim(), "aluminum", "paint", "emissive")
            True
            >>> material_id = get_material_id(material.GetPrim())
            >>> material_id
            2305
        
    """
ATTRIBUTES: dict = {'none': 0, 'emissive': 1, 'retroreflective': 2, 'single_sided': 4, 'visually_transparent': 8}
ATTR_ATTRIBUTE: str = 'omni:simready:nonvisual:attributes'
ATTR_BASE: str = 'omni:simready:nonvisual:base'
ATTR_COATING: str = 'omni:simready:nonvisual:coating'
ATTR_PREFIX: str = 'omni:simready:nonvisual'
BASE_MATERIALS: dict = {'none': 0, 'aluminum': 1, 'steel': 2, 'oxidized_steel': 3, 'iron': 4, 'oxidized_iron': 5, 'silver': 6, 'brass': 7, 'bronze': 8, 'oxidized_bronze_patina': 9, 'tin': 10, 'plastic': 11, 'fiberglass': 12, 'carbon_fiber': 13, 'vinyl': 14, 'plexiglass': 15, 'pvc': 16, 'nylon': 17, 'polyester': 18, 'clear_glass': 19, 'frosted_glass': 20, 'one_way_mirror': 21, 'mirror': 22, 'ceramic_glass': 23, 'asphalt': 24, 'concrete': 25, 'leaf_grass': 26, 'dead_leaf_grass': 27, 'rubber': 28, 'wood': 29, 'bark': 30, 'cardboard': 31, 'paper': 32, 'fabric': 33, 'skin': 34, 'fur_hair': 35, 'leather': 36, 'marble': 37, 'brick': 38, 'stone': 39, 'gravel': 40, 'dirt': 41, 'mud': 42, 'water': 43, 'salt_water': 44, 'snow': 45, 'ice': 46, 'calibration_lambertion': 47}
COATINGS: dict = {'none': 0, 'paint': 1, 'clearcoat': 2, 'paint_clearcoat': 3}
GLASS_BASE: dict = {'clear_glass': 19, 'frosted_glass': 20, 'one_way_mirror': 21, 'mirror': 22, 'ceramic_glass': 23}
METALS_BASE: dict = {'aluminum': 1, 'steel': 2, 'oxidized_steel': 3, 'iron': 4, 'oxidized_iron': 5, 'silver': 6, 'brass': 7, 'bronze': 8, 'oxidized_bronze_patina': 9, 'tin': 10}
NONE_BASE: dict = {'none': 0}
OTHER_BASE: dict = {'asphalt': 24, 'concrete': 25, 'leaf_grass': 26, 'dead_leaf_grass': 27, 'rubber': 28, 'wood': 29, 'bark': 30, 'cardboard': 31, 'paper': 32, 'fabric': 33, 'skin': 34, 'fur_hair': 35, 'leather': 36, 'marble': 37, 'brick': 38, 'stone': 39, 'gravel': 40, 'dirt': 41, 'mud': 42, 'water': 43, 'salt_water': 44, 'snow': 45, 'ice': 46, 'calibration_lambertion': 47}
POLYMERS_BASE: dict = {'plastic': 11, 'fiberglass': 12, 'carbon_fiber': 13, 'vinyl': 14, 'plexiglass': 15, 'pvc': 16, 'nylon': 17, 'polyester': 18}
