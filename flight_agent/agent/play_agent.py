import torch
from torch import nn
import flight_agent.agent.state as state
from flight_agent.game import FlightGame
from flight_agent.agent.nn import NN

game = FlightGame()


model = NN()
model.load_state_dict(torch.load("flight_model.pt"))

while game.done != True:
    input = torch.tensor(state.give_state(game.get_state()), dtype=torch.float32)
    pred = model(input)
    pred_labels = (pred >= 0.5)

    game.step(pred_labels)
print(game.score)

