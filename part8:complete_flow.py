import os

import fields2cover as f2c
import math

# Set F2C_DATA_PATH if the Fields2Cover data folder is elsewhere
DATA_PATH = os.path.join(os.environ.get("F2C_DATA_PATH", os.path.expanduser("~/Fields2Cover/data")), "")

field = f2c.Parser().importFieldGml(DATA_PATH + "test1.xml")
f2c.Transform.transformToUTM(field)

robot = f2c.Robot(2.0, 6.0);
robot.setMinTurningRadius(2);
const_hl = f2c.HG_Const_gen()
no_hl = const_hl.generateHeadlands(field.getField(), 3.0 * robot.getWidth())
bf = f2c.SG_BruteForce()
swaths = bf.generateSwaths(math.pi, robot.getCovWidth(), no_hl.getGeometry(0))
snake_sorter = f2c.RP_Snake()
swaths = snake_sorter.genSortedSwaths(swaths)
path_planner = f2c.PP_PathPlanning()
dubins = f2c.PP_DubinsCurves()
path = path_planner.planPath(robot, swaths, dubins);

path_gps = f2c.Transform.transformToPrevCRS(path, field);
path_gps.saveToFile("path.csv");

f2c.Visualizer.figure()
f2c.Visualizer.plot(path)
f2c.Visualizer.show()
