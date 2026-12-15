from flight_agent.game import FlightGame
import flight_agent.agent.state as state
from flight_agent.agent.nn import NN
import torch
import random

def test(count):
    model = NN()
    model.load_state_dict(torch.load("flight_model.pt"))
    count_model = 0
    count_random = 0
    for i in range(count):
        game = FlightGame(i)
        while game.score != 100 and game.done !=True:
            input = torch.tensor(state.give_state(game.get_state()), dtype=torch.float32)
            pred = model(input)
            pred_labels = (pred >= 0.5)
            game.step(pred_labels)
            if game.score == 100:
                count_model+=1
        game = FlightGame(i)
        while game.score != 100 and game.done != True:
            game.step(random.random()<0.5)
        if game.score == 100:
            count_random+=1
        
    print("score for the model: "+str(count_model/count))
    print("score for the random model: "+str(count_random/count))

test(100)


            
        


