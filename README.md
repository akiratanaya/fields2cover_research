# Fields2Cover Research

Python experiments for learning coverage path planning with [Fields2Cover](https://github.com/Fields2Cover/Fields2Cover), following the library's pipeline step by step.

| Script | Topic |
| --- | --- |
| `part1:basic_types.py` | Basic geometry types |
| `part2:Objective_functions.py` | Objective functions |
| `part3:Headland_generator.py` | Headland generation |
| `part4:swath_generator.py` | Swath generation |
| `part5:route_planning.py` | Route planning |
| `part6:path_planning.py` | Path planning with turning curves |
| `part7:cell_decomposition.py` | Cell decomposition |
| `part8:complete_flow.py` | Complete flow from field file to path |

## Requirements

- Python 3
- Fields2Cover with its Python bindings
- GDAL Python bindings (`osgeo`), used in part 1

## Usage

```bash
python3 "part1:basic_types.py"
```

Part 8 reads data from `~/Fields2Cover/data`. Set `F2C_DATA_PATH` to use another folder.
