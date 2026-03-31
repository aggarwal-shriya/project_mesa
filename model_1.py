from mesa import Agent, Model
from mesa.time import BaseScheduler

class SimpleAgent(Agent):
    def _init_(self, unique_id, model):
        super()._init_(unique_id, model)

    def step(self):
        print(f"Agent {self.unique_id} is acting")


class SimpleModel(Model):
    def __init__(self, N):
        self.num_agents = N
        self.schedule = BaseScheduler(self)

        for i in range(self.num_agents):
            agent = SimpleAgent(i, self)
            self.schedule.add(agent)

    def step(self):
        self.schedule.step()


model = SimpleModel(3)

for i in range(5):
    print(f"Step {i}")
    model.step()