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

**In development.** I've outlined the game and the training plan. The first milestone is a playable version with manual controls.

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

| Purpose | Planned technology |
| --- | --- |
| Game and training | Python 3.13 |
| Graphics and controls | Pygame |

## Getting Started

Clone the project and create a virtual environment in PowerShell.

```powershell
git clone https://github.com/Kris-Winters/flight-agent.git
cd flight-agent
py -3.13 -m venv .venv
```

The game and training scripts are still to come.

## Evaluations

How much better does the trained agent fly than one that picks actions at random?

I'll test both agents on the same courses, using seeds held back from training. Each gap cleared earns one point. I'll report the average score and how often each agent clears the first gap.

## AI Use

AI will build the game environment.
