from mesa import Agent, Model
from mesa.time import BaseScheduler
import random


# Agent class
class PersonAgent(Agent):
    def _init_(self, unique_id, model):
        super()._init_(unique_id, model)

        # define attribute clearly
        self.infected = random.choice([True, False])

    def step(self):
        # safety check (IMPORTANT)
        if not hasattr(self, "infected"):
            print(f"Agent {self.unique_id} has no infected attribute")
            return

        if self.infected:
            for agent in self.model.schedule.agents:

                # skip self
                if agent is self:
                    continue

                # ensure agent is correct type
                if isinstance(agent, PersonAgent):
                    if not agent.infected and random.random() < 0.2:
                        agent.infected = True

        print(f"Agent {self.unique_id} infected: {self.infected}")


# Model class
class DiseaseModel(Model):
    def __init__(self, N):
        self.schedule = BaseScheduler(self)

        for i in range(N):
            agent = PersonAgent(i, self)
            self.schedule.add(agent)


    def step(self):
        self.schedule.step()


# run model
model = DiseaseModel(5)

for i in range(5):
    print(f"\nStep {i}")
    model.step()