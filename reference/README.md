# Reference experiments

The final entry points are:
- `train_j3a_multisource.py`
- `compare_j3a_pga_test.py`

Selected earlier experiments:

| Experiment | Purpose | Outcome |
|---|---|---|
| Guan spectral MLP | Establish spectral/structural predictor | Initialization for hybrid |
| Guan J3a hybrid | Add raw-motion LSTM | Selected pretrained checkpoint |
| Multi-source two-head model | Separate response definitions | Constant within-building predictions detected |
| Simple pooled LSTM | Test direct pooled regression | Weak ranking and SMC calibration |
| Pretrained pooled J3a hybrid | Final selected approach | See final development and test metrics |

Some earlier scripts remain in the repository root because the final
pipeline imports their feature construction and evaluation functions.