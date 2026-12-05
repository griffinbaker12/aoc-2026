with open('input.txt') as f:
    grid = f.read().strip().splitlines()

    trees = []
    for r in range(len(grid)):
      for c in range(len(grid[0])):
        if grid[r][c] != '#':
          continue
        trees.append((r,c))
    print(trees)

    ct = 0
    for i in range(len(trees)):
      tlr, tlc = trees[i] 
      if tlr == len(grid)-1 or tlc == len(grid[0])-1:
        continue
      for (tr, tc) in trees[i+1:]:
        # skip any that are not bottom lefts
        if tc > tlc or tr <= tlr :
          continue
        # (0,2) + (2, 1)
        vert, hor = (tr-tlr), (tlc-tc)
        # 2, 1

        # add ver1, hor2 to each point
        for (r, c) in (trees[i], (tr, tc)):
          rr = hor+r
          cc = vert+c
          if rr >= len(grid) or cc >= len(grid[0]):
            break
          elif grid[rr][cc] != '#':
            break
        else:
          ct+=1

    print(ct)

    # p1
    # ct = 0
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
    #                 ct += 1
    #             checked+=1
    #             # need to inc checked too
