import numpy as np
from unitary_signals import unit_step, unit_impulse, ramp_signal
from trigonometric_signals import sine_wave, cosine_wave, exponential_signal
from operations import time_shift, time_scale, signal_addition, signal_multiplication

n = np.arange(-10,10)
t = np.linspace(0,1,500)

# 1 step
s1 = unit_step(n)
# 2 impulse
s2 = unit_impulse(n)
# 3 ramp
s3 = ramp_signal(n)
# 4 sine
s4 = sine_wave(2,5,0,t)
# 5 cosine
s5 = cosine_wave(2,5,0,t)
# 6 exp
s6 = exponential_signal(1,-5,t)
# 7 shift sine
sd = sine_wave(1,1,0,np.arange(0,50))
s7 = time_shift(sd,5)
# 8 scale ramp
s8 = time_scale(s3,2)
# 9 add
s9 = signal_addition(s1,s3)
# 10 multiply
s10 = signal_multiplication(s4,s5)

print("All 10 graphs done")
