import gymnasium as gym
import numpy as np


class GridWorldEnv(gym.Env):
    def __init__(self, grid_size: list, start: list, goal: list, walls: list = None, cliff: list = None):
        self.grid_size = grid_size
        self.start = start
        self.goal = goal
        self.state = None
        self.grid = np.zeros(grid_size, dtype=int).tolist()
        self.grid[goal[0]][goal[1]] = 'G'
        if walls is not None:
            for wall in walls:
                self.grid[wall[0]][wall[1]] = 'W'
        if cliff is not None:
            for c in cliff:
                self.grid[c[0]][c[1]] = 'C'

        self.terminated = None
        self.truncated = None

        self.action_space = gym.spaces.Discrete(4)

        self.observation_space = gym.spaces.Box(low=0, high=max(grid_size), shape=(2,), dtype=int)

    def reset(self, state=None, seed=None, option=None):
        self.state = self.start.copy() if state is None else state
        r, c = self.state
        if self.grid[r][c] == 'W':
            self.terminated = True
            self.truncated = False
        elif self.grid[r][c] == 'G':
            self.terminated = True
            self.truncated = False
        else:
            self.terminated = False
            self.truncated = False
        return self.state, {}

    def step(self, action):
        reward = 0
        pre_state = self.state.copy()
        a = self.get_action(action)
        if a == 'up':
            if self.state[0] == 0:
                reward -= 1
            else:
                self.state[0] -= 1
        elif a == 'down':
            if self.state[0] == len(self.grid) - 1:
                reward -= 1
            else:
                self.state[0] += 1
        elif a == 'left':
            if self.state[1] == 0:
                reward -= 1
            else:
                self.state[1] -= 1
        elif a == 'right':
            if self.state[1] == len(self.grid[0]) - 1:
                reward -= 1
            else:
                self.state[1] += 1

        next_cell = self.grid[self.state[0]][self.state[1]]

        if next_cell == 'W':
            reward -= 1
            self.state = pre_state
        elif next_cell == 'C':
            reward -= 10
            self.terminated = True
        elif next_cell == 'G':
            reward += 10
            self.terminated = True
        else:
            reward -= 0.1

        return self.state, reward, self.terminated, self.truncated, {}

    def get_action(self, action_index: int):
        action = {
            0: "up",
            1: "down",
            2: "left",
            3: "right"
        }
        return action.get(action_index, "unknown action")

    def render(self):
        output = ""
        for r_index, i in enumerate(self.grid):
            for c_index, j in enumerate(i):
                if [r_index, c_index] == self.state:
                    output += "A "
                elif j == "W":
                    output += "W "
                elif j == "G":
                    output += "G "
                elif j == "C":
                    output += "C "
                else:
                    output += ". "
            output += "\n"
        print(output)
