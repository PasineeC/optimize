from collections import deque

def load_map_from_file(map_fname):
    towns = {}
    roads = {}
    
    with open(map_fname, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # split เป็นส่วน: เมืองหลัก + connections
            base, *connections = line.split(",")
            if ":" not in base:
                continue

            # base town
            base_name, coords_or_conn = base.split(":", 1)
            base_name = base_name.strip()

            # ถ้ามีพิกัด
            coords_or_conn = coords_or_conn.strip()
            if coords_or_conn and coords_or_conn[0].isdigit():
                coords = coords_or_conn.split()
                towns[base_name] = (int(coords[0]), int(coords[1]) if len(coords) > 1 else 0)
                conns = connections
            else:
                towns[base_name] = (0, 0)
                conns = [coords_or_conn] + connections

            if base_name not in roads:
                roads[base_name] = {}

            # loop ทุก connection (แยกด้วย comma)
            for conn in conns:
                conn = conn.strip()
                if not conn:
                    continue
                if ":" in conn:
                    dest, dist = conn.split(":", 1)
                    dest = dest.strip()
                    dist = int(dist.strip())
                    if dest not in roads:
                        roads[dest] = {}
                    roads[base_name][dest] = dist
                    roads[dest][base_name] = dist

        return {"location": towns, "transit": roads}

    towns = {}
    roads = {}
    
    with open(map_fname, "r") as f:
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
            options.append( (road, town) )
        
        return options

    def goal_test(self, town):
        return town == self.goal

class Town:
    def __init__(self, name, parent=None, action=None):
        self.name = name       # Current town name
        self.parent = parent   # Previous town OBJECT!
        self.action = action   # Which road has been taken from previous town to the current town
                    
    def path(self):
        x = self
        result = [x.name]
        while x.parent is not None:
            result.append(x.parent.name)
            x = x.parent
        return result

    def expand(self, problem):
        nexts = []

        for road, next_town in problem.successor(self.name):
            nexts.append(Town(next_town, self, road))
        
        return nexts

    def __str__(self):
        from_town = "nowhere"
        if self.parent is not None:
            from_town = self.parent.name
        thru = "nothing"
        if self.action is not None:
            thru = self.action
            
        return self.name + f" (from {from_town} thru {thru})"

def P2_route(map_fname, start, goal):
    romania_map = load_map_from_file(map_fname)
    romania = SimpleRoutingProblem(romania_map, start, goal) 
    problem = romania

    fringe = deque()  # ใช้ deque สำหรับ BFS แทน list       
    route = ""                     
    fringe.append(Town(problem.initial))
    visited = set()  # เพิ่ม visited set เพื่อป้องกัน infinite loop

    while len(fringe) > 0:   
        candidate = fringe.popleft()  # ใช้ popleft() สำหรับ BFS
        
        if candidate.name in visited:
            continue
        visited.add(candidate.name)

        if problem.goal_test(candidate.name): 
            list = candidate.path()[::-1]
            for i in list:
                if i == goal :
                    route += i
                else :
                    route += i + " - "
            break

        fringe.extend(candidate.expand(problem))   # Expand the fringe 

    return route

if __name__ == "__main__":
    r = P2_route("P2romania.txt", "Bucharest", "Sibiu")
    print(r)