from mesa import Agent, Model
from mesa.time import BaseScheduler


# This class defines what an agent is and what it does
class SimpleAgent(Agent):
    def _init_(self, unique_id, model):
        # unique_id helps identify each agent
        # model connects agent to the overall system
        super()._init_(unique_id, model)

    def step(self):
        # this function runs every step of the simulation
        print(f"Agent {self.unique_id} is acting")


# This class defines the overall model (system)
class SimpleModel(Model):
    def __init__(self, N):
        # N = number of agents
        self.num_agents = N
        
        # scheduler decides which agent acts and when
        self.schedule = BaseScheduler(self)

        # creating agents and adding them to scheduler
        for i in range(self.num_agents):
            agent = SimpleAgent(i, self)
            self.schedule.add(agent)

    def step(self):
        # this runs one step of the simulation
        self.schedule.step()


# creating the model with 3 agents
model = SimpleModel(3)

# running the model for 5 steps
for i in range(5):
    print(f"Step {i}")
    model.step()