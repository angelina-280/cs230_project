"""Controlled GM encoder experiment: mask-aware temporal max pooling.

Place in model/net_debug.py. The original model/net.py is not changed.
Uses the same single-layer LSTM, dense head, initial weights and compile
configuration as the existing model; only the temporal readout changes.
Requires the Keras 3 API (tf.keras.ops), consistent with the existing model.
"""
import tensorflow as tf
from model.net import build_model as build_original_model


def build_model(params):
    """Replace final-state readout with max pooling over valid LSTM steps."""
    if params.num_layers != 1:
        raise ValueError('This controlled variant expects the original single-layer LSTM.')
    keras = tf.keras
    ops = keras.ops

    # Build the original model first, so its seed-dependent initial weights,
    # structural branch, head, and compile settings are retained exactly.
    original = build_original_model(params)
    original_lstm = original.get_layer('lstm')
    masking = original.get_layer('masking')
    motion = original.get_layer('motion').output
    struct = original.get_layer('struct').output

    # Same recurrent layer configuration; expose all hidden states instead
    # of just the final one. Copy its initial weights from the original.
    config = original_lstm.get_config()
    config['return_sequences'] = True
    sequence_lstm = keras.layers.LSTM.from_config(config)
    sequence = sequence_lstm(masking.output)
    sequence_lstm.set_weights(original_lstm.get_weights())

    # Derive the mask from the ORIGINAL motion input, not the zeroed output
    # of Masking. True zero accelerations remain valid; only padding is excluded.
    # Shape: (batch, time, 1), broadcast across the hidden dimension.
    valid = ops.any(ops.not_equal(motion, masking.mask_value), axis=-1, keepdims=True)

    # Hidden outputs of the existing tanh LSTM are bounded by [-1, 1].
    # Replace padded positions by a value below any valid activation so that
    # padding cannot win a max, including when every valid value is negative.
    # Guan records are nonempty and the debug builder rejects the pad sentinel
    # in real acceleration arrays, so every sample has valid timesteps.
    masked_sequence = ops.where(valid, sequence, -1e9)
    pooled = ops.max(masked_sequence, axis=1)  # (batch, hidden_dim)

    # Reuse the original dense layers and their original initial weights.
    combined = original.get_layer('concatenate')([pooled, struct])
    dense = original.get_layer('dense')(combined)
    drift = original.get_layer('drift')(dense)
    model = keras.Model(inputs=original.inputs, outputs=drift,
                        name='lstm_temporal_maxpool')

    # Preserve the original optimizer, loss, metrics and learning rate.
    # These are configuration values, not trained optimizer state.
    model.compile_from_config(original.get_compile_config())
    if model.count_params() != original.count_params():
        raise ValueError('Pooling changed the number of model parameters.')
    return model
