import fields2cover as f2c
import math

rand = f2c.Random(42)
robot = f2c.Robot(2.0, 6.0)
const_hl = f2c.HG_Const_gen()
field = rand.generateRandField(1e4, 5)
cells = field.getField()
no_hl = const_hl.generateHeadlands(cells, 3.0 * robot.getWidth())
bf = f2c.SG_BruteForce()
swaths = bf.generateSwaths(math.pi, robot.getCovWidth(), no_hl.getGeometry(0))
snake_sorter = f2c.RP_Snake()
swaths = snake_sorter.genSortedSwaths(swaths)

robot.setMinTurningRadius(2)  # m
robot.setMaxDiffCurv(0.1);  # 1/m^2
path_planner = f2c.PP_PathPlanning()

# Dubins curves
dubins = f2c.PP_DubinsCurves()
path_dubins = path_planner.planPath(robot, swaths, dubins);

f2c.Visualizer.figure()
f2c.Visualizer.plot(path_dubins)
f2c.Visualizer.show()

# Dubins curves with Continuous curvature
dubins_cc = f2c.PP_DubinsCurvesCC();
path_dubins_cc = path_planner.planPath(robot, swaths, dubins_cc);

# Reeds-Shepp curves
reeds_shepp = f2c.PP_ReedsSheppCurves();
path_reeds_shepp = path_planner.planPath(robot, swaths, reeds_shepp);

# Reeds-Shepp curves with Continuous curvature
reeds_shepp_hc = f2c.PP_ReedsSheppCurvesHC();
path_reeds_shepp_hc = path_planner.planPath(robot, swaths, reeds_shepp_hc);

