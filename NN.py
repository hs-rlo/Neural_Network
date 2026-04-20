import tensorflow as tf
import numpy as np
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense

model = Sequential([Dense(units=1, input_shape=[1])])
model.compile(optimizer='sgd', loss='mean_squared_error')

xs = np.array([-1.0,2.0,5.0,-8.0,5.6,1.2], dtype= float)
ys = np.array([2.0,3.5,1.5,2.9,6.0,8.0], dtype = float)

model.fit(xs,ys, epochs=500)
print(model.predict([8.0]))
print("Here is what i learned: {}".format(l0.get_weights()))
