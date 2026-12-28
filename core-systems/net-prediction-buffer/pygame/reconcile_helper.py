# Swarm Game Script Library | Client Prediction Ring Buffer Helper (Python Pygame, python)
# License: MIT (c) 2026 Swarm No Mistakes | https://www.swarmnomistakes.com/
#
# Setup:
# 1. Companion module for prediction_buffer.py.

import math


def needs_correction(predicted, authoritative, tol=0.05):
    return math.hypot(predicted[0] - authoritative[0], predicted[1] - authoritative[1]) > tol


def replay_inputs(authoritative_state, pending_inputs, simulate_step):
    state = authoritative_state
    for _tick, input_data in pending_inputs:
        state = simulate_step(state, input_data)
    return state
