import fields2cover as f2c

# 1. Using x and y coordinates
p1 = f2c.Point(1.2, 3.4)
print ("point 1 ", p1)


# 2.Using x,y and z coordinates
p2= f2c.Point(1.1, 2.2, 3.3)
print("point 2 ", p2)

# 3. Using OGRPoint from GDAL
from osgeo import ogr
ogrpoint = ogr.Geometry(ogr.wkbPoint)
ogrpoint.AddPoint(11, 22)
p3 = f2c.Point()
p3.importFromWkt(ogrpoint.ExportToWkt())
print("Point 3:", p3)

# 4. Creating an empty F2CPoint and setting its components using setX/setY/setZ. 
# The components can be also read with getX/getY/getZ.
p4 = f2c.Point()
p4.setX(4.0);
p4.setZ(1.0);
print("Point 4: ", p4,
    ". Its components are: {x: ", p4.getX(),
    ", y: ", p4.getY(),
    ", z: ", p4.getZ(), "}")

# 5. Creating an empty F2CPoint and importing its components.
p5 = f2c.Point()
p5.importFromWkt("POINT (0 4)")
print("Point 5:", p5)


# basic types are shared pointers 
print("Access to OGRPoints: ", p4.distance(p5));
print("Without accessing: ", p4.distance(p5));


# Initialize a F2CLineString
# 1. Create an empty F2CLineString and adding several F2CPoint:
line1 = f2c.LineString()
line1.addPoint(3,0)
line1.addPoint(p5)
print("Length of line 1: ", line1.length())

# 2. Give a sequence of F2CPoint
line2 = f2c.LineString();
[line2.addPoint(p) for p in [f2c.Point(1, 0), f2c.Point(1, 1), f2c.Point(0, 1)]];
print("Length of line 2: ", line2.length());


# Initialize a F2ClinearRing
ring = f2c.LinearRing();
[ring.addPoint(p) for p in [f2c.Point(1,1), f2c.Point(1,2), f2c.Point(2,2), f2c.Point(1,1)]];
print("Area of the ring: ", ring.area())


# Initialize othe Collections 
lines = f2c.MultiLineString();
lines.addGeometry(line1);
lines.addGeometry(line2);
print("Lines have length: ", end="")
for i in range(lines.size()):
  print(lines.getGeometry(i).length(), end = ", ")
print("\n")

outter_ring = f2c.LinearRing();
[outter_ring.addGeometry(p) for p in [  \
  f2c.Point(0, 0), f2c.Point(2, 0), f2c.Point(2, 2), f2c.Point(0, 2), f2c.Point(0, 0)]]

inner_ring = f2c.LinearRing();
[inner_ring.addGeometry(p) for p in [  \
  f2c.Point(0.5, 0.5), f2c.Point(1.5, 0.5), f2c.Point(1.5, 1.5),  \
  f2c.Point(0.5, 1.5), f2c.Point(0.5, 0.5)]];
cell = f2c.Cell();
cell.addRing(outter_ring);
cell.addRing(inner_ring);
print("The area of the cell is: ", cell.area(), "\n");

# A F2CCells (f2c::types::Cells) is a multipolygon. It contains zero, one or several F2CCell on it.
cells = f2c.Cells();
cells.addGeometry(cell);
print("The area of the cells is: ", cells.area(), "\n\n")

# Lastly, F2CMultiPoint (f2c::types::MultiPoint) is a collection of F2CPoint
points = f2c.MultiPoint();
[points.addGeometry(p) for p in [f2c.Point(1, 2), f2c.Point(3, 4)]];
print("Points contains ", points.size(), " points.");
points.addPoint(5, 6);
print("Points contains ", points.size(), " points.");
points.addPoint(p5);
print("Points contains ", points.size(), " points.");

# Accessing elements in collections 
p_0 = points.getGeometry(0);
print("First point in points: ", p_0, "\n")

p_0 *= 1e5
print("Modified p_0: ", p_0);
print("First point in points without modification: ", points.getGeometry(0));
points.setGeometry(0, p_0);
print("Modified first point in points: ", points.getGeometry(0));


# F2CRobot
robot = f2c.Robot(3.0, 39.0)
# getWidth/setWidth: get/set the width of the robot. If something is closer than this value from the robot, we can expect it will be hit.
# getCovWidth/setCovWidth: get/set the coverage width of the robot, also called operational width. This parameter defines the width of the swaths in the field.
# getMinTurningRadius/setMinTurningRadius and getMaxCurv/setMaxCurv: get/set the minimum turning radius or the maximum curvature, respectively. Both are saved as the same parameter, as maximum curvature is the inverse of the minimum turning radius.
# getMaxDiffCurv/setMaxDiffCurv: get/set the maximum linear change of the curvature.
# getCruiseVel/setCruiseVel: get/set the speed of the vehicle when traveling through the field.
# getTurnVel/setTurnVel: get/set the speed of the vehicle when making turns or going through the headlands.


# F2CSwath, F2CSwaths and F2CSwathsByCells
# F2CSwath : satu lintasan tunggal (satu jalur lurus, dengan lebar tertentu)
# F2CSwaths : kumpulan beberapa F2CSwath yang mencakup satu F2CCell (satu area/petak lahan)
# F2CSwathsByCells : kumpulan F2CSwaths untuk banyak F2CCell sekaligus

# F2CRoute
# titik penghubung, tapi masih berupa garis lurus abstrak. Swath yang sudah diluruskan

# F2CPath
# Route yang sudah diterjemahkan jadi jalur fisik yang bisa dieksekusi
# sudah ada kurva belok (Dubins/Reeds-Shepp), sudah ada kecepatan di tiap titik

# Visualizing Fields2cover data
f2c.Visualizer.figure()
f2c.Visualizer.plot(lines)
f2c.Visualizer.show()
f2c.Visualizer.save("Tutorial_image.png")
