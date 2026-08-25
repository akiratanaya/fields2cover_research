import fields2cover as f2c
import math

rand = f2c.Random(100);
field = rand.generateRandField(1e4, 5);
cells = field.getField();
robot = f2c.Robot(2.0, 26.0);

# Metaheuristics for route planning
# Metode ini digunakan untuk lahan yang bentuknya kompleks atau rumit. 
# Algoritma akan mencari rute terpendek secara otomatis menggunakan pustaka pemproses (Google OR-Tools).

const_hl = f2c.HG_Const_gen();
mid_hl = const_hl.generateHeadlands(cells, 1.5 * robot.getWidth());
no_hl = const_hl.generateHeadlands(cells, 3.0 * robot.getWidth());

bf = f2c.SG_BruteForce();
swaths = bf.generateSwaths(math.pi/2.0, robot.getCovWidth(), no_hl);

route_planner = f2c.RP_RoutePlannerBase();
route = route_planner.genRoute(mid_hl, swaths);

# Known patterns
rand = f2c.Random(42);
robot = f2c.Robot(2.0, 6.0);
const_hl = f2c.HG_Const_gen();
field = rand.generateRandField(1e4, 5);
cells = field.getField();
no_hl = const_hl.generateHeadlands(cells, 3.0 * robot.getWidth());
bf = f2c.SG_BruteForce();
swaths = bf.generateSwaths(math.pi, robot.getCovWidth(), no_hl.getGeometry(0));

# Boustrophedon order 
boustrophedon_sorter = f2c.RP_Boustrophedon();
swaths = boustrophedon_sorter.genSortedSwaths(swaths);

# Snake Order
snake_sorter = f2c.RP_Snake();
swaths = snake_sorter.genSortedSwaths(swaths);

# SpiralOrder
spiral_sorter = f2c.RP_Spiral(6);
swaths = spiral_sorter.genSortedSwaths(swaths);

# Custom
custom_order = f2c.RP_CustomOrder([0, 1, 2, 3, 4])
swaths = custom_order.genSortedSwaths(swaths)


