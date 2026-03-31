from mesa import Agent, Model
from mesa.time import BaseScheduler
import random


# This agent represents a moving entity
class MovingAgent(Agent):
    def _init_(self, unique_id, model):
        super()._init_(unique_id, model)

        # every agent MUST have position
        self.position = random.randint(0, 10)

    def step(self):
        # safety check (prevents attribute error)
        if not hasattr(self, "position"):
            print(f"Agent {self.unique_id} has no position")
            return

        # move left or right randomly
        move = random.choice([-1, 1])
        self.position += move

        print(f"Agent {self.unique_id} position: {self.position}")


# This defines the overall model
class MovementModel(Model):
    def __init__(self, N):
        # scheduler manages execution
        self.schedule = BaseScheduler(self)

        # create agents and add to scheduler
        for i in range(N):
            agent = MovingAgent(i, self)
            self.schedule.add(agent)

    def step(self):
        # run one step of simulation
        self.schedule.step()


# create model with 3 agents
model = MovementModel(3)

# run simulation for 5 steps
for i in range(5):
    print(f"\nStep {i}")
    model.step()