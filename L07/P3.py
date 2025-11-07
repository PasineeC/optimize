from collections import deque
import heapq

def load_map_from_file(map_fname):
    # towns = {}
    # roads = {}
    
    # with open(map_fname, "r") as f:
    #     for line in f:
    #         line = line.strip()
    #         if not line:
    #             continue
            
    #         # แทนที่ ',' ด้วย ';' แล้วค่อย split
    #         parts = line.replace(",", ";").split(";")
    #         base = parts[0].strip()
            
    #         if ":" not in base:
    #             continue

    #         base_name, coords = base.split(":", 1)
    #         base_name = base_name.strip()
    #         coords = coords.strip().split()
            
    #         # ถ้าเจอ 2 ค่า → คือ coordinates
    #         if len(coords) == 2 and coords[0].isdigit() and coords[1].isdigit():
    #             towns[base_name] = (int(coords[0]), int(coords[1]))
    #         else:
    #             # ถ้าไม่เจอพิกัด ให้เก็บ dummy
    #             towns[base_name] = (0, 0)

    #         if base_name not in roads:
    #             roads[base_name] = {}

    #         # parse connections
    #         for conn in parts[1:]:
    #             conn = conn.strip()
    #             if not conn:
    #                 continue
    #             if ":" in conn:
    #                 dest, dist = conn.split(":", 1)
    #                 dest = dest.strip()
    #                 dist = int(dist.strip())
    #                 if dest not in roads:
    #                     roads[dest] = {}
    #                 roads[base_name][dest] = dist
    #                 roads[dest][base_name] = dist  # bidirectional

    #     return {"location": towns, "transit": roads}

    towns = {}
    roads = {}
    
    with open("map_fname", "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            parts = line.split(";")
            base = parts[0].strip()
            base_name, coords = base.split(":")
            base_name = base_name.strip()
            coords = coords.strip().split(",")
            towns[base_name] = (int(coords[0]), int(coords[1]))
            
            if base_name not in roads:
                roads[base_name] = {}
            
            for conn in parts[1:]:
                if ":" in conn:
                    dest, dist = conn.split(":", 1) 
                    dest = dest.strip()
                    dist = int(dist.strip())
                    if base_name not in roads:
                        roads[base_name] = {}
                    if dest not in roads:
                        roads[dest] = {}
                    roads[base_name][dest] = dist
                    roads[dest][base_name] = dist  # bidirectional
    
    return {"location": towns, "transit": roads}

class SimpleRoutingProblem:
    "The problem of searching a graph from one node to another."
    def __init__(self, local_map, initial, goal):
        self.map = local_map
        self.initial = initial
        self.goal = goal

    def successor(self, current_town):
        options = []
        for town in self.map['transit'][current_town].keys():
            next_town = town
            road = current_town + '-' + town
            distance = self.map['transit'][current_town][town]
            options.append( (road, town, distance) )
        
        return options

    def goal_test(self, town):
        return town == self.goal

class Town:
    def __init__(self, name, parent=None, action=None, path_cost=0):
        self.name = name       # Current town name
        self.parent = parent   # Previous town OBJECT!
        self.action = action   # Which road has been taken from previous town to the current town
        self.path_cost = path_cost  # Total cost from start to this town
                    
    def path(self):
        x = self
        result = [x.name]
        while x.parent is not None:
            result.append(x.parent.name)
            x = x.parent
        return result

    def expand(self, problem):
        nexts = []

        for road, next_town, distance in problem.successor(self.name):
            new_cost = self.path_cost + distance
            nexts.append(Town(next_town, self, road, new_cost))
        
        return nexts

    def __str__(self):
        from_town = "nowhere"
        if self.parent is not None:
            from_town = self.parent.name
        thru = "nothing"
        if self.action is not None:
            thru = self.action
            
        return self.name + f" (from {from_town} thru {thru}, cost: {self.path_cost})"

    def __lt__(self, other):
        return self.path_cost < other.path_cost

def P3_route(map_fname, start, goal):
    romania_map = load_map_from_file(map_fname)
    romania = SimpleRoutingProblem(romania_map, start, goal) 
    problem = romania

    # Use priority queue for uniform-cost search
    fringe = []
    heapq.heappush(fringe, Town(problem.initial))
    route = ""
    visited = set()

    while len(fringe) > 0:   
        candidate = heapq.heappop(fringe)  # Get lowest cost node
        
        if candidate.name in visited:
            continue
        visited.add(candidate.name)

        if problem.goal_test(candidate.name): 
            path_list = candidate.path()[::-1]
            for i, town in enumerate(path_list):
                if i == len(path_list) - 1:  # Last town
                    route += town
                else:
                    route += town + " - "
            break

        # Expand and add to fringe with costs
        for next_town in candidate.expand(problem):
            if next_town.name not in visited:
                heapq.heappush(fringe, next_town)

    return route

# Test function
if __name__ == "__main__":
    r = P3_route('P2romania.txt', 'Arad', 'Bucharest')
    print(r)