import fields2cover as f2c

rand = f2c.Random(100);
field = rand.generateRandField(1e4, 5);
cells = field.getField();
robot = f2c.Robot(2.0, 26.0);

const_hl = f2c.HG_Const_gen();
no_hl = const_hl.generateHeadlands(cells, 3.0 * robot.getWidth());
print("The complete area is ", cells.area(),
    ", and the area without headlands is ", no_hl.area());

f2c.Visualizer.figure()
f2c.Visualizer.plot(cells)
f2c.Visualizer.plot(no_hl)
f2c.Visualizer.show()
