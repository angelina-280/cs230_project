# actual neural-network architecture

import tensorflow as tf

from model.data_loader import PAD_VALUE


def build_model(params):
    """Many-to-one LSTM.
    Ground motion sequence -> LSTM -> final hidden state,
    concatenated with structural properties -> Dense (ReLU) -> max story drift.
    """
    motion = tf.keras.Input(shape=(None, 1), name="motion")       # (batch, time, 1)
    struct = tf.keras.Input(shape=(params.num_struct_features,), name="struct")

    # Masking tells the LSTM to skip padded time steps
    x = tf.keras.layers.Masking(mask_value=PAD_VALUE)(motion)
    for i in range(params.num_layers):
        is_last = i == params.num_layers - 1
        x = tf.keras.layers.LSTM(params.hidden_dim,
                                 return_sequences=not is_last,
                                 dropout=params.dropout)(x)

    x = tf.keras.layers.Concatenate()([x, struct])
    x = tf.keras.layers.Dense(params.hidden_dim, activation="relu")(x)
    out = tf.keras.layers.Dense(1, name="drift")(x)

    model = tf.keras.Model(inputs={"motion": motion, "struct": struct}, outputs=out)
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=params.learning_rate,
                                           clipnorm=1.0),  # stabilizes RNN training
        loss="mse",
        metrics=["mae"],
    )
    return model