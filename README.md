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

**In development.** The game has manual controls and can also run without a window. The neural network and training loop are still to come.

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

## Getting Started

Run these commands in PowerShell to install Pygame in the project's virtual environment.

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

## Evaluations

How much better does the trained agent fly than one that picks actions at random?

I'll test both agents on the same courses, using seeds held back from training. Each gap cleared earns one point. I'll report the average score and how often each agent clears the first gap.

## AI Use

Claude Opus 5.5 made the game environment.
