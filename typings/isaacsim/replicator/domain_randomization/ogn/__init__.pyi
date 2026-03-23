from __future__ import annotations
from . import OgnCountIndicesDatabase
from . import OgnIntervalFilteringDatabase
from . import OgnOnRLFrameDatabase
from . import OgnRandom3fDatabase
from . import OgnWritePhysicsArticulationViewDatabase
from . import OgnWritePhysicsRigidPrimViewDatabase
from . import OgnWritePhysicsSimulationContextDatabase
from . import tests
__all__: list[str] = ['OgnCountIndicesDatabase', 'OgnIntervalFilteringDatabase', 'OgnOnRLFrameDatabase', 'OgnRandom3fDatabase', 'OgnWritePhysicsArticulationViewDatabase', 'OgnWritePhysicsRigidPrimViewDatabase', 'OgnWritePhysicsSimulationContextDatabase', 'tests']
_NODE_IMPLEMENTATIONS: dict = {'OgnRandom3fDatabase': python.nodes.OgnRandom3f.OgnRandom3f, 'OgnWritePhysicsRigidPrimViewDatabase': python.nodes.OgnWritePhysicsRigidPrimView.OgnWritePhysicsRigidPrimView, 'OgnOnRLFrameDatabase': python.nodes.OgnOnRLFrame.OgnOnRLFrame, 'OgnWritePhysicsArticulationViewDatabase': python.nodes.OgnWritePhysicsArticulationView.OgnWritePhysicsArticulationView, 'OgnCountIndicesDatabase': python.nodes.OgnCountIndices.OgnCountIndices, 'OgnIntervalFilteringDatabase': python.nodes.OgnIntervalFiltering.OgnIntervalFiltering, 'OgnWritePhysicsSimulationContextDatabase': python.nodes.OgnWritePhysicsSimulationContext.OgnWritePhysicsSimulationContext}
