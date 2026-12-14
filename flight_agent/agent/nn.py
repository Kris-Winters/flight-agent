import torch
from torch import nn
import flight_agent.agent.state as state 
from flight_agent.game import FlightGame

game = FlightGame()


linear_layer = nn.Linear(in_features=5,out_features=1)

input = torch.tensor(state.give_state(game.get_state()), dtype=torch.float32)

print(linear_layer(input))


