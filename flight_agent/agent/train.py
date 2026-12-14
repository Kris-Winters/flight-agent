from tqdm import tqdm
import torch
from torch import nn, distributions
from torch.distributions import Bernoulli
import flight_agent.agent.state as state
from flight_agent.game import FlightGame
from flight_agent.agent.nn import NN

FLIGHT = 0.001
LOST = -0.5
SUCCESS = 0.7


model = NN()
device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")

def play_flight(model):
    probs:list[torch.Tensor] = []
    rewards:list[float] = []
    game = FlightGame()
    while game.done != True:

        input = torch.tensor(state.give_state(game.get_state()), dtype=torch.float32)
        pred = model(input)

        out = Bernoulli(pred)
        score = game.score
        move = out.sample()
        game.step(move)

        if game.score>score:
            rewards.append(SUCCESS)
        elif game.done == False:
            rewards.append(FLIGHT)
        probs.append(out.log_prob(move))
        
    rewards.append(LOST)
    return rewards,probs,game.score
play_flight(model=model)

def future_rewards(rewards:list[float]):
    
    rrewards:list[float] = []
    total = 0.0
    for reward in reversed(rewards):
        total += reward
        rrewards.append(total)
    return [*reversed(rrewards)]


    


