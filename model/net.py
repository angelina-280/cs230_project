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

    if params.num_layers < 1:
        raise ValueError("num_layers must be at least 1")

    motion = keras.Input(
        shape=(None, 1),
        name="motion",
    )

    struct = keras.Input(
        shape=(params.num_struct_features,),
        name="struct",
    )

    # ---------------------------------------------------------
    # Ground-motion branch
    # ---------------------------------------------------------
    x = keras.layers.Masking(
        mask_value=PAD_VALUE,
        name="motion_mask",
    )(motion)

    for index in range(params.num_layers):
        is_last = index == params.num_layers - 1

        x = keras.layers.LSTM(
            params.hidden_dim,
            return_sequences=not is_last,
            dropout=params.dropout,
            name=f"gm_lstm_{index + 1}",
        )(x)

    # ---------------------------------------------------------
    # Structural-feature masking
    # ---------------------------------------------------------
    observed = ops.isfinite(struct)

    sentinels = getattr(
        params,
        "struct_unknown_values",
        [-999.0],
    )

    for sentinel in sentinels:
        observed = ops.logical_and(
            observed,
            ops.not_equal(struct, float(sentinel)),
        )

    # Use where, not multiplication: NaN * 0 remains NaN.
    clean_struct = ops.where(
        observed,
        struct,
        ops.zeros_like(struct),
    )

    unknown_indicators = ops.cast(
        ops.logical_not(observed),
        struct.dtype,
    )

    # ---------------------------------------------------------
    # Fusion and prediction
    # ---------------------------------------------------------
    x = keras.layers.Concatenate(name="fusion")([
        x,
        clean_struct,
        unknown_indicators,
    ])

    x = keras.layers.Dense(
        params.hidden_dim,
        activation="relu",
        name="head",
    )(x)

    # Retain your existing linear regression output.
    out = keras.layers.Dense(
        1,
        name="drift",
    )(x)

    model = keras.Model(
        inputs={
            "motion": motion,
            "struct": struct,
        },
        outputs=out,
        name="multisource_masked_gm_lstm",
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