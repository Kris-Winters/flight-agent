from tqdm import tqdm
import torch
from torch import nn, distributions
from torch.distributions import Bernoulli
import flight_agent.agent.state as state
from flight_agent.game import FlightGame
from flight_agent.agent.nn import NN

FLIGHT = 0.002
LOST = -2.0
SUCCESS = 1.0


model = NN()
device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")
optimizer = torch.optim.Adam(model.parameters(),lr=0.002)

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
    print(game.score)
    return rewards,probs,game.score

def future_rewards(rewards:list[float]):
    
    rrewards:list[float] = []
    total = 0.0
    for reward in reversed(rewards):
        total += reward
        rrewards.append(total)
    return [*reversed(rrewards)]


def train_model(model,optimizer,rounds):
    model.train()
    for i in range(rounds):
        rewards,prob,result = play_flight(model)
        reward_to_go = future_rewards(rewards)
        returns = torch.tensor(reward_to_go)
        norm_reard_to_go = (returns - returns.mean())/ (returns.std()+float(1e-8))
        loss = -(norm_reard_to_go *torch.stack(prob).squeeze()).sum()
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        torch.save(model.state_dict(), "flight_model.pt")
    




train_model(model,optimizer,50000)