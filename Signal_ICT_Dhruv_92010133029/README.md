# Signal_ICT_Dhruv_92010133029

This is a custom Python package for signal processing.

## Features
- Unitary signals: unit step, unit impulse, ramp
- Trigonometric signals: sine, cosine, exponential
- Operations: time shift, time scale, addition, multiplication

## Usage
```python
from signal_ICT_Dhruv_92010133029 import unit_step, sine_wave

n = range(-5,6)
unit_step(n)

import numpy as np
t = np.linspace(0,1,100)
sine_wave(1,5,0,t)
