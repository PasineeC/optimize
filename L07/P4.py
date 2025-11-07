from collections import deque

class MissionaryCannibalProblem:
    def __init__(self, initial, goal):
        self.initial = initial
        self.goal = goal
        
    def is_valid_state(self, state):
        """Check if a state is valid (no missionaries outnumbered by cannibals)"""
        m_wait, c_wait, m_cross, c_cross, boat = state
        
        # Check waiting side: if there are missionaries, they must not be outnumbered
        if m_wait > 0 and m_wait < c_wait:
            return False
            
        # Check crossed side: if there are missionaries, they must not be outnumbered  
        if m_cross > 0 and m_cross < c_cross:
            return False
            
        # Check for negative numbers (impossible states)
        if m_wait < 0 or c_wait < 0 or m_cross < 0 or c_cross < 0:
            return False
            
        return True
    
    def get_actions(self, state):
        """Get all possible boat actions from current state"""
        m_wait, c_wait, m_cross, c_cross, boat_on_waiting = state
        actions = []
        
        # Possible boat combinations: (1,0), (0,1), (1,1), (2,0), (0,2)
        possible_moves = [(1, 0), (0, 1), (1, 1), (2, 0), (0, 2)]
        
        for m_boat, c_boat in possible_moves:
            if boat_on_waiting:
                # Boat goes from waiting side to crossed side
                # Check if we have enough people on waiting side
                if m_wait >= m_boat and c_wait >= c_boat:
                    new_state = (m_wait - m_boat, c_wait - c_boat, 
                               m_cross + m_boat, c_cross + c_boat, 0)
                    if self.is_valid_state(new_state):
                        actions.append((m_boat, c_boat))
            else:
                # Boat goes from crossed side to waiting side
                # Check if we have enough people on crossed side
                if m_cross >= m_boat and c_cross >= c_boat:
                    new_state = (m_wait + m_boat, c_wait + c_boat,
                               m_cross - m_boat, c_cross - c_boat, 1)
                    if self.is_valid_state(new_state):
                        actions.append((m_boat, c_boat))
        
        return actions
    
    def apply_action(self, state, action):
        """Apply an action to a state and return the new state"""
        m_wait, c_wait, m_cross, c_cross, boat_on_waiting = state
        m_boat, c_boat = action
        
        if boat_on_waiting:
            # Boat goes from waiting side to crossed side
            new_state = (m_wait - m_boat, c_wait - c_boat,
                        m_cross + m_boat, c_cross + c_boat, 0)
        else:
            # Boat goes from crossed side to waiting side
            new_state = (m_wait + m_boat, c_wait + c_boat,
                        m_cross - m_boat, c_cross - c_boat, 1)
        
        return new_state
    
    def is_goal(self, state):
        """Check if state is the goal state"""
        return state == self.goal

class SearchNode:
    def __init__(self, state, parent=None, action=None):
        self.state = state
        self.parent = parent
        self.action = action
    
    def get_path(self):
        """Get the sequence of actions from initial state to this state"""
        actions = []
        node = self
        while node.parent is not None:
            actions.append(node.action)
            node = node.parent
        return actions[::-1]  # Reverse to get actions in correct order

def P4_crossriver(initial):
    """
    Solve the missionary-cannibal problem using breadth-first search
    
    Args:
        initial: tuple (m_wait, c_wait, m_cross, c_cross, boat_on_waiting)
    
    Returns:
        list of tuples representing boat actions: [(m_boat, c_boat), ...]
    """
    # Determine goal state: everyone should be on crossed side
    total_missionaries = initial[0] + initial[2]
    total_cannibals = initial[1] + initial[3]
    goal = (0, 0, total_missionaries, total_cannibals, 0)
    
    # Create problem instance
    problem = MissionaryCannibalProblem(initial, goal)
    
    # BFS to find solution
    queue = deque([SearchNode(initial)])
    visited = set([initial])
    
    while queue:
        current_node = queue.popleft()
        current_state = current_node.state
        
        # Check if we reached the goal
        if problem.is_goal(current_state):
            return current_node.get_path()
        
        # Explore all possible actions
        for action in problem.get_actions(current_state):
            new_state = problem.apply_action(current_state, action)
            
            if new_state not in visited:
                visited.add(new_state)
                new_node = SearchNode(new_state, current_node, action)
                queue.append(new_node)
    
    # No solution found
    return []

# Test the function
if __name__ == "__main__":
    # Test with the given example
    result = P4_crossriver((2, 2, 1, 1, 1))
    print(result)
    
    # Test with classic 3-3-0-0-1 problem
    print("Classic 3 missionaries, 3 cannibals:")
    result_classic = P4_crossriver((3, 3, 0, 0, 1))
    print(result_classic)