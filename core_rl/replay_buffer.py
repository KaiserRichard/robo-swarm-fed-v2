# core_rl/replay_buffer.py

import numpy as np
import torch

class ReplayBuffer:
    def __init__(self, obs_dim, size, device="cpu"):
        self.device = device
        # Pre-allocate memory using NumPy
        self.obs1_buf = np.zeros([size, obs_dim], dtype=np.float32)
        self.obs2_buf = np.zeros([size, obs_dim], dtype=np.float32)
        
        # int64 is required by PyTorch for the action 'gather' operation
        self.acts_buf = np.zeros(size, dtype=np.int64) 
        
        # float32 is better for math operations later (e.g., Q_target = r + gamma * maxQ * (1-d))
        self.rews_buf = np.zeros(size, dtype=np.float32)
        self.done_buf = np.zeros(size, dtype=np.float32) 
        
        self.ptr, self.size, self.max_size = 0, 0, size

    def store(self, obs, act, rew, next_obs, done):
        # Write data at the current pointer location
        self.obs1_buf[self.ptr] = obs
        self.obs2_buf[self.ptr] = next_obs
        self.acts_buf[self.ptr] = act
        self.rews_buf[self.ptr] = rew
        self.done_buf[self.ptr] = done
        
        # Update pointer and size
        self.ptr = (self.ptr + 1) % self.max_size
        self.size = min(self.size + 1, self.max_size)

    def sample_batch(self, batch_size=32):
        # Generate random indices
        idxs = np.random.randint(0, self.size, size=batch_size)
        
        # Convert the NumPy slices directly to PyTorch tensors and send to device
        # torch.as_tensor is highly efficient as it avoids copying memory if possible
        return (
            torch.as_tensor(self.obs1_buf[idxs], device=self.device),
            torch.as_tensor(self.acts_buf[idxs], device=self.device),
            torch.as_tensor(self.rews_buf[idxs], device=self.device),
            torch.as_tensor(self.obs2_buf[idxs], device=self.device),
            torch.as_tensor(self.done_buf[idxs], device=self.device)
        )

    def __len__(self):
        return self.size