import heapq

def heuristic(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar(start, goal, grid):

    neighbors = [(0,1),(1,0),(-1,0),(0,-1)]

    close_set = set()
    came_from = {}

    gscore = {start:0}
    fscore = {start:heuristic(start,goal)}

    oheap = []
    heapq.heappush(oheap,(fscore[start],start))

    while oheap:

        current = heapq.heappop(oheap)[1]

        if current == goal:
            path=[]
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        close_set.add(current)

        for i,j in neighbors:

            neighbor = current[0]+i, current[1]+j

            tentative_g = gscore[current] + 1

            if neighbor in close_set:
                continue

            if tentative_g < gscore.get(neighbor,99999):

                came_from[neighbor]=current
                gscore[neighbor]=tentative_g
                fscore[neighbor]=tentative_g + heuristic(neighbor,goal)

                heapq.heappush(oheap,(fscore[neighbor],neighbor))

    return []