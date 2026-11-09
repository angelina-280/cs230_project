"""
TASK: Define the many-to-one LSTM architecture for predicting max interstory drift ratios (IDRs) from ground motions (GMs) and building params

Model inputs:
    1. GM acceleration history: (batch_size, time_steps, 1)
    2. Building structural params: (batch_size, num_struct_features)

Model architecture:
    GM --> Masking --> LSTM --> Final hidden state

Model output:
    One predicted max IDR per building vs GM sample

Training:
    Optimizer: Adam
    Loss function: Mean Squared Error (MSE)
    Evaluation metric: Mean Absolute Error (MAE)
"""

import tensorflow as tf
from model.data_loader import PAD_VALUE


def build_model(params):
    """
    - Construct and compile the LSTM model using the hyperparams specified in experiments/base_model/params.json
    """
    # Define the ground-motion input as a variable-length acceleration sequence with one feature (acceleration) per time step
    # Setting as None allows different GM durations
    motion = tf.keras.Input(shape=(None, 1), name="motion")

    # Define the building parameter input as a fixed-length feature vector
    struct = tf.keras.Input(
        shape=(params.num_struct_features,),
        name="struct"
    )

    # Mask padded ground-motion timesteps so they are ignored by the LSTM
    # PAD_VALUE = -999.0 must match the padding value in data_loader.py
    x = tf.keras.layers.Masking(mask_value=PAD_VALUE)(motion)

    # Process the acceleration history using one or more LSTM layers
    # Each LSTM learns temporal relationships within the GM
    for i in range(params.num_layers):
        # Intermediate LSTM layers return the full hidden-state sequence to the next LSTM layer. The final layer returns one hidden vector
        is_last = i == params.num_layers - 1
        x = tf.keras.layers.LSTM(
            params.hidden_dim,
            return_sequences=not is_last,
            dropout=params.dropout
        )(x)

    # Combine the final LSTM representation of the GM w/ the building's normalized structural params
    x = tf.keras.layers.Concatenate()([x, struct])

    # Fully connected layer with ReLU activation learns nonlinear relationships between GM characteristics, building params, and structural response
    x = tf.keras.layers.Dense(
        params.hidden_dim,
        activation="relu"
    )(x)

    # Output 1 predicted max IDR for each building vs GM pair (linear activation is used for continuous regression)
    out = tf.keras.layers.Dense(1, name="drift")(x)

    # Construct the model with 2 inputs and 1 regression output
    model = tf.keras.Model(
        inputs={"motion": motion, "struct": struct},
        outputs=out
    )

    # Compile the model using Adam optimization
    # Gradient clipping limits gradient norms to improve training stability
    # MSE is minimized during training; MAE is monitored for evaluation
    model.compile(
        optimizer=tf.keras.optimizers.Adam(
            learning_rate=params.learning_rate,
            clipnorm=1.0
        ),
        loss="mse",
        metrics=["mae"],
    )

    return model