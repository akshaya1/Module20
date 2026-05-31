import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

X = np.array([1, 2, 3, 4, 5])
y = np.array([100, 200, 300, 400, 500])

model = Sequential([
    Dense(1, input_shape=(1,))
])

model.compile(optimizer='adam', loss='mse')

model.fit(X, y, epochs=100, verbose=0)

prediction = model.predict(np.array([6]))

print("Predicted Price:", prediction[0][0])