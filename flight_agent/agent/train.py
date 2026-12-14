from tqdm import tqdm
import torch
from torch import nn, distributions
from torch.distributions import Bernoulli
import flight_agent.agent.state as state
from flight_agent.game import FlightGame
from flight_agent.agent.nn import NN




model = NN()
device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")

def play_flight():
    game = FlightGame()
    while game.done != True:
        input = torch.tensor(state.give_state(game.get_state()), dtype=torch.float32)
        pred = model(input)
        out = Bernoulli(pred)
        game.step(out.sample())
    print(game.score)


