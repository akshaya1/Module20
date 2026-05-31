import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

X = np.array([
    [25, 1000],
    [35, 3000],
    [45, 5000],
    [55, 7000]
])

y = np.array([0, 0, 1, 1])

model = Sequential([
    Dense(8, activation='relu', input_shape=(2,)),
    Dense(1, activation='sigmoid')
])

model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

model.fit(X, y, epochs=100, verbose=0)

prediction = model.predict(np.array([[40, 4000]]))

print("Churn Probability:", prediction[0][0])