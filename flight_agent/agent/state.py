
def give_state(state:dict)-> list[float]:
    info = []
    info.append(state["bird_y"])
    info.append(state["bird_velocity"])
    info.append(state["gate_distance"])
    info.append(state["gap_top"])
    info.append(state["gap_bottom"])

    return info

