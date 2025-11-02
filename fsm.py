from server import ZeroMQServer

possible_states = ["WAIT", "ROAM", "TARGET_FOUND",
                   "WALK", "BATTERY_LOW", "CHARGER_FOUND"]

class FSM:
    def __init__(self):
        self.state = "WAIT"
        print(f"Initial state: {self.state}")

    def transition(self, new_state):
        if new_state in possible_states:
            print(f"Transitioning from {self.state} to {new_state}")
            self.state = new_state
        else:
            print(f"Invalid state transition attempted: {new_state}")

    def get_state(self):
        return self.state
    
    def run(self):
        server = ZeroMQServer()
        
        while True:
            command = server.listen()
            if command == "WAIT":
                print("In WAIT state")
            elif command == "ROAM":
                print("In ROAM state")
            elif command == "TARGET_FOUND":
                print("In TARGET_FOUND state")
            elif command == "WALK":
                print("In WALK state")
            elif command == "BATTERY_LOW":
                print("In BATTERY_LOW state")
            elif command == "CHARGER_FOUND":
                print("In CHARGER_FOUND state")
                