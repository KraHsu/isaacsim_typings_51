from __future__ import annotations
from . import OgnIsaacArticulationControllerDatabase
from . import OgnIsaacArticulationStateDatabase
from . import OgnIsaacCreateRenderProductDatabase
from . import OgnIsaacCreateViewportDatabase
from . import OgnIsaacGenerateRGBADatabase
from . import OgnIsaacGetViewportRenderProductDatabase
from . import OgnIsaacReadEnvVarDatabase
from . import OgnIsaacReadFilePathDatabase
from . import OgnIsaacScaleToFromStageUnitDatabase
from . import OgnIsaacSetCameraOnRenderProductDatabase
from . import OgnIsaacSetViewportResolutionDatabase
from . import OgnIsaacTestNodeDatabase
from . import tests
__all__: list[str] = ['OgnIsaacArticulationControllerDatabase', 'OgnIsaacArticulationStateDatabase', 'OgnIsaacCreateRenderProductDatabase', 'OgnIsaacCreateViewportDatabase', 'OgnIsaacGenerateRGBADatabase', 'OgnIsaacGetViewportRenderProductDatabase', 'OgnIsaacReadEnvVarDatabase', 'OgnIsaacReadFilePathDatabase', 'OgnIsaacScaleToFromStageUnitDatabase', 'OgnIsaacSetCameraOnRenderProductDatabase', 'OgnIsaacSetViewportResolutionDatabase', 'OgnIsaacTestNodeDatabase', 'tests']
_NODE_IMPLEMENTATIONS: dict = {'OgnIsaacSetViewportResolutionDatabase': python.nodes.OgnIsaacSetViewportResolution.OgnIsaacSetViewportResolution, 'OgnIsaacCreateViewportDatabase': python.nodes.OgnIsaacCreateViewport.OgnIsaacCreateViewport, 'OgnIsaacGetViewportRenderProductDatabase': python.nodes.OgnIsaacGetViewportRenderProduct.OgnIsaacGetViewportRenderProduct, 'OgnIsaacReadFilePathDatabase': python.nodes.OgnIsaacReadFilePath.OgnIsaacReadFilePath, 'OgnIsaacArticulationControllerDatabase': python.nodes.OgnIsaacArticulationController.OgnIsaacArticulationController, 'OgnIsaacReadEnvVarDatabase': python.nodes.OgnIsaacReadEnvVar.OgnIsaacReadEnvVar, 'OgnIsaacCreateRenderProductDatabase': python.nodes.OgnIsaacCreateRenderProduct.OgnIsaacCreateRenderProduct, 'OgnIsaacTestNodeDatabase': python.nodes.OgnIsaacTestNode.OgnIsaacTestNode, 'OgnIsaacSetCameraOnRenderProductDatabase': python.nodes.OgnIsaacSetCameraOnRenderProduct.OgnIsaacSetCameraOnRenderProduct, 'OgnIsaacArticulationStateDatabase': python.nodes.OgnIsaacArticulationState.OgnIsaacArticulationState, 'OgnIsaacGenerateRGBADatabase': python.nodes.OgnIsaacGenerateRGBA.OgnIsaacGenerateRGBA, 'OgnIsaacScaleToFromStageUnitDatabase': python.nodes.OgnIsaacScaleToFromStageUnit.OgnIsaacScaleToFromStageUnit}
