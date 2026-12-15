 <div align="center">

<img src="docs/images/banner.svg" width="640" alt="Flight Agent — a blue pixel bird flying through mountain ruins">

**Can a neural network learn when to flap?**

A little bird flies forward on its own. The agent has two choices each frame — flap or glide.

[Kris Winters](https://github.com/Kris-Winters)

<p>
  <img src="https://img.shields.io/badge/Python-3.13-3370D4?style=flat-square&amp;labelColor=152946" alt="Python 3.13">
  <img src="https://img.shields.io/badge/Game-Pygame-178064?style=flat-square&amp;labelColor=152946" alt="Pygame">
  <img src="https://img.shields.io/badge/Training-Reinforcement%20Learning-4344A2?style=flat-square&amp;labelColor=152946" alt="Reinforcement learning">
</p>

[Getting Started](#getting-started) · [Evaluations](#evaluations) · [Report a Bug](https://github.com/Kris-Winters/flight-agent/issues/new)

</div>

## Project Status

I trained the agent overnight using REINFORCE in PyTorch. It cleared **100 pipes on all 100 courses** in the [evaluation](#evaluations).

## The Agent Flying

In a separate flight, I let the agent keep going until I stopped it manually after more than 2,000 pipes. The clip shows it passing pipe 1,437.

<div align="center">
  <img src="docs/images/agent-flying.gif" width="480" alt="The trained agent flies between stone pillars with a score of 1,437">
</div>

## Preview

<table>
  <tr>
    <th width="50%">Flap</th>
    <th width="50%">Glide</th>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/flap.svg" width="270" alt="The bird flaps to reach a higher gap"></td>
    <td align="center"><img src="docs/images/glide.svg" width="270" alt="The bird glides toward a lower gap"></td>
  </tr>
</table>

In these sketches, the dotted line shows the bird's path. A flap gives it a quick upward push. When it glides, gravity pulls it down.

## Tech Stack

| Purpose | Technology |
| --- | --- |
| Game logic | Python 3.13 |
| Graphics and controls | Pygame |
| Neural network and training | PyTorch |

## Getting Started

Run these commands in PowerShell to install Pygame, PyTorch and tqdm in the project's virtual environment.

```powershell
git clone https://github.com/Kris-Winters/flight-agent.git
cd flight-agent
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Launch the game from the project folder.

```powershell
.\.venv\Scripts\python.exe play.py
```

Press **Space**, **Up**, **W** or the **left mouse button** to start and flap. Let the bird glide between taps. After a crash, use the same controls to return to the title screen. Press **Esc** or **Q** to quit.

To practice the same course on every restart, add `--seed 7` to the launch command.

### Train the agent

```powershell
.\.venv\Scripts\python.exe -m flight_agent.agent.train
```

Training saves the model to `flight_model.pt` after every flight, so you can stop it at any time with **Ctrl+C**.

### Watch the agent

```powershell
.\.venv\Scripts\python.exe -m flight_agent.agent.watch_agent
```

This loads `flight_model.pt` and opens the game window. After a crash, it prints the score and starts a new flight. Press **Esc** or **Q** to quit.

## Evaluations

I flew both agents on the same 100 courses using seeds 0 through 99. Each flight ended when the bird crashed or cleared 100 pipes.

| Agent | Flights that cleared 100 pipes |
| --- | ---: |
| Trained agent | 100/100 |
| Random agent | 0/100 |

The trained agent flapped when the network output was at least 0.5. The random agent had a 50% chance of flapping each frame, regardless of the bird's position.

Run the evaluation from the project folder.

```powershell
.\.venv\Scripts\python.exe -m flight_agent.agent.evaluate
```

## AI Use

Claude Opus 5.5 made the game environment.
