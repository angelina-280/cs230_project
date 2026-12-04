"""
GM LSTM + masked structural features.

Inputs:
    motion: (batch, time, 1)
    struct: (batch, num_struct_features)

Structural masking:
    NaN, infinity, and configured sentinel values are unknown.
    Unknown values are replaced with zero.
    Unknown indicators are concatenated with the cleaned features.

Motion masking:
    PAD_VALUE timesteps are ignored by the LSTM.
"""

import tensorflow as tf

from model.data_loader import PAD_VALUE


def build_model(params):
    keras = tf.keras
    ops = keras.ops

    motion = keras.Input(
        shape=(None, 1), name="motion"
    )
    struct = keras.Input(
        shape=(params.num_struct_features,),
        name="struct",
    )

    gm = keras.layers.Masking(
        mask_value=PAD_VALUE,
        name="motion_mask",
    )(motion)

    for index in range(params.num_layers):
        gm = keras.layers.LSTM(
            params.hidden_dim,
            return_sequences=(
                index < params.num_layers - 1
            ),
            dropout=params.dropout,
            name=f"gm_lstm_{index + 1}",
        )(gm)

    observed = ops.isfinite(struct)

    for sentinel in getattr(
        params, "struct_unknown_values", [-999.0]
    ):
        observed = ops.logical_and(
            observed,
            ops.not_equal(struct, float(sentinel)),
        )

    clean_struct = ops.where(
        observed,
        struct,
        ops.zeros_like(struct),
    )

    unknown = ops.cast(
        ops.logical_not(observed),
        struct.dtype,
    )

    h = keras.layers.Concatenate(name="fusion")([
        gm,
        clean_struct,
        unknown,
    ])

    h = keras.layers.Dense(
        params.hidden_dim,
        name="shared_dense",
    )(h)

    h = keras.layers.LeakyReLU(
        negative_slope=0.1,
        name="shared_activation",
    )(h)

    # A single pooled drift-ratio prediction for either source.
    output = keras.layers.Dense(
        1, name="drift"
    )(h)

    model = keras.Model(
        inputs={
            "motion": motion,
            "struct": struct,
        },
        outputs=output,
        name="multisource_masked_singlehead",
    )

    model.compile(
        optimizer=keras.optimizers.Adam(
            learning_rate=params.learning_rate,
            clipnorm=1.0,
        ),
        loss="mse",
        metrics=["mae"],
    )

    return model