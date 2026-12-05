# #...#
# .....
# ..#.#
# .....
# #.#.#
import math
verts = set()
with open('input.txt') as f:
    grid = f.read().strip().splitlines()
    max_row_check = math.ceil(len(grid) / 2)
    max_col_check = math.ceil(len(grid[0]) / 2)
    sq_ct = 0

    # assuming this holds for now
    for r in range(len(grid)-1):
        for c in range(len(grid[0])-1):
            if grid[r][c] != '#':
                continue
            # find 1 edge, and then other 2 must follow the inverse of pattern
            # that found the other one
            # TODO: find every other '#' from here 
            # and you flip the r + c once you have the other

            # topl, (r3, c0); (ro, c3)
            # bl, ; (r0, c3) 

    print(sq_ct)
    # p1
    # for r in range(len(grid)-1):
    #     for c in range(len(grid[0])-1):
    #         if grid[r][c] != '#':
    #             continue
    #         # check other dirs for squares from that point 
    #         rr, cc = r+1, c
    #         # just keep set of corners to check
    #         corners_check = []
    #         while rr < len(grid):
    #             if grid[rr][cc] != '#':
    #                 rr += 1
    #                 continue
    #             corners_check.append((rr, cc))
    #             rr+=1
    #             if grid[rr][cc] != '#':
    #                 rr += 1
    #                 continue:
    #             corners_check.append((rr, cc))
    #             rr+=1
    #         # pop of the corners, destrucutre
    #         to_check, checked = len(corners_check), 0
    #         while checked < to_check:
    #             rr, cc = corners_check[checked]
    #             side_len = 0
    #             side_len = rr-r
    #             # check other directions
    #             c_check = c+side_len
    #             if c_check >= len(grid[0]):
    #                 # ensure this is right...
    #                 checked+=1
    #                 continue
    #             elif grid[r][c_check] == '#' and grid[rr][c_check] == '#':
    #                 sq_ct += 1
    #             checked+=1
    #             # need to inc checked too
