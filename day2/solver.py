from collections import Counter
import math

waypoints = "roygbv"
with open("input.txt") as f:
    prog = f.read().strip()
    waypoints = waypoints * math.ceil((len(prog) / len(waypoints))) * len(waypoints)
    assert(len(waypoints) > len(prog)), "waypoints must be larger"
    
    # p1
    # cwpi, d = 0, 0
    # # stop: next waypoint to search for
    # for stop in prog:
    #     print("next stop:", stop, "cwpi:", waypoints[cwpi], "dist travelled:", d)
    #     if waypoints[cwpi] == stop:
    #         d+=1
    #         cwpi += 1
    #     while waypoints[cwpi] != stop:
    #         d+=1
    #         cwpi+=1
    # print(d)

    # want to find the max distance left at any point (ensuring you don't exhaust stops)
    freq = Counter(prog)
    curr, d = "r", 0
    while freq.total() != 0:
        print("starting freq:", freq)

        # exhaust curr until it's 0
        while freq.get(curr):
            d += 6
            freq[curr] -= 1
            print("curr:", curr, "d:", d)

        if freq.total() == 0:
            break

        # then of available steps, find max remaining
        # and this can basically be search for key in 
        # waypoints, and last you see before value again
        # is where to stop
        # roygbiv
        # curr is b
        wpi, sub_d = waypoints.find(curr), 0
        i = wpi+1
        while waypoints[wpi] != waypoints[i]:
            if waypoints[i] in freq:
                curr = waypoints[i]
                sub_d = i - wpi
            i += 1 

        d += sub_d
        print("curr:", curr, "sub_d:", sub_d, "d:", d)

        if freq[curr] != 0:
            freq[curr] -= 1

    print(d)
