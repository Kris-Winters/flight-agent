
def give_state(state:dict)-> list[float]:
    info = []
    info.append(state["bird_y"]/160)
    info.append(state["bird_velocity"]/4)
    info.append(state["gate_distance"]/240)
    info.append(state["gap_top"]/160)
    info.append(state["gap_bottom"]/160)

    return info

