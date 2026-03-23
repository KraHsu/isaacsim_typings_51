from __future__ import annotations
from . import OgnAckermannControllerDatabase
from . import OgnAckermannControllerDeprecatedDatabase
from . import OgnAckermannDatabase
from . import OgnCheckGoal2DDatabase
from . import OgnHolonomicControllerDatabase
from . import OgnHolonomicRobotUsdSetupDatabase
from . import OgnQuinticPathPlannerDatabase
from . import OgnStanleyControlPIDDatabase
from . import tests
__all__: list[str] = ['OgnAckermannControllerDatabase', 'OgnAckermannControllerDeprecatedDatabase', 'OgnAckermannDatabase', 'OgnCheckGoal2DDatabase', 'OgnDifferentialControllerDatabase', 'OgnHolonomicControllerDatabase', 'OgnHolonomicRobotUsdSetupDatabase', 'OgnQuinticPathPlannerDatabase', 'OgnStanleyControlPIDDatabase', 'tests']
OgnDifferentialControllerDatabase = None
_NODE_IMPLEMENTATIONS: dict = {'OgnHolonomicControllerDatabase': python.nodes.OgnHolonomicController.OgnHolonomicController, 'OgnStanleyControlPIDDatabase': python.nodes.OgnStanleyControlPID.OgnStanleyControlPID, 'OgnCheckGoal2DDatabase': python.nodes.OgnCheckGoal2D.OgnCheckGoal2D, 'OgnQuinticPathPlannerDatabase': python.nodes.OgnQuinticPathPlanner.OgnQuinticPathPlanner, 'OgnAckermannControllerDeprecatedDatabase': python.nodes.OgnAckermannControllerDeprecated.OgnAckermannControllerDeprecated, 'OgnAckermannControllerDatabase': python.nodes.OgnAckermannController.OgnAckermannController, 'OgnAckermannDatabase': python.nodes.OgnAckermann.OgnAckermann, 'OgnHolonomicRobotUsdSetupDatabase': python.nodes.OgnHolonomicRobotUsdSetup.OgnHolonomicRobotUsdSetup}
