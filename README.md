# cs230_project
This project investigates the use of deep learning to predict maximum interstory drift ratios (IDRs) of buildings subjected to earthquake ground motions (GMs). The primary objective is to identify governing ground motions for individual buildings to support preliminary seismic response screening.

## Datasets and preprocessing
Two datasets are combined in the final training pipeline: **Guan** (simulated structural responses) and **SMC** (recorded building responses from the Strong Motion Center/CESMD).

- `data/raw/Guan/`: original downloaded Guan data.
- `data/processed/Guan/`: processed building properties, acceleration histories and IDR labels. The Guan experiments use 621 buildings and 240 GMs, with 149,039 valid pairs after excluding Guan-885/GM71.
- `web_scraping/`: SMC building metadata and data collection/processing files.
- `SMC_building_parameters_combined_updated`: manually reviewed SMC building-parameter inventory, updated with fundamental periods where sufficient information is available.
- `build_cesmd_dataset.py`: gathers the ZIP archives associated with SMC buildings after the building metadata has been reviewed.
- `update_periods.py`: estimates fundamental periods for eligible buildings using code-based methods.
- `model/data_loader.py`: loads the training, development and test samples and prepares the data for training.

## Final training
For the training of the model, there are 3 primary py files of note: 
1. train_j3a_multisource.py 
    This if the final training pipeline that produces the weights of the model by loading the pretrained J3a hybrid model that is trained only on Guan data and applying it with the combined dataset of Guan and SMC. Within this file, the two datasets are made compatible and masking is added for unknown inputs of the SMC data set to prevent training on an unknown variable. 

2. compare_j3a_pga_test.py 
    This is the held-out evaluation on the test data which reports results using the PGA method (the ground motion with the largest PGA is the govrning ground motion, which means it produces the highest IDR) versus that of the model for held-out data on the Guan dataset and SMC dataset. 

3. model/data_loader.py 
    This file preps the data into its train, development, and test sets. 

These files are of note and are therefore left in the primary path as they were key iterations involved in the final development model: train_expanded_structural_debug.py, train_multiperiod_full_debug.py, train_spectral_mlp_debug.py, evaluate_spectral_debug.py

Also, the train_raw_hybrid_debug.py is the model in which the final training model has its weights initialized from and follows a similar hybrid architecture. 

The final experiment results can be found at this directory: experiments/j3a_from_best_train1/
The initial training can be found here: artifacts/pretrained/j3a_guan_hybrid_best_rank.keras
The held-out test results can be found here: experiments/j3a_from_best_train1/test_comparison/

## Training iteration history
 The files used to condut model improvement iterations are archived in `reference/Iterations/`. The filenames below identify the scripts used during development (note that some earlier versions of the debug scripts were revised in place).

### A–D: Baseline and controlled learning verification
| Run | Configuration | Training pairs | Primary scripts | Key finding |
| --- | --- | ---: | --- | --- |
| A | Original many-to-one LSTM; 39 structural features; final hidden state; linear output; MSE | Original Guan train split 60-20-20 | `train.py`, `model/net.py`, `evaluate.py` | Initial accuracy approximately 9% which motivated diagnostic experiments. |
| B1 | One building, ten GMs; final hidden state; unscaled IDR | 10 | `train_debug.py`, `evaluate_debug.py` | Poor GM learning; R² = −0.251. |
| B2 | B1 with IDR targets multiplied by 100 | 10 | `train_debug.py`, `evaluate_debug.py`, `inspect_lstm_debug.py` | Nearly constant predictions; R² = −0.323. |
| B3 | B2 with temporal max pooling | 10 | `train_debug.py`, `model/net_debug.py`, `evaluate_debug.py` | R² = 0.984; top-1 = 100% on the memorization subset. |
| C1 | Ten buildings, one GM; unscaled IDR | 10 | `train_debug.py`, `evaluate_debug.py` | Poor structural learning; R² = −21.367. |
| C2 | C1 with IDR targets multiplied by 100 | 10 | `train_debug.py`, `evaluate_debug.py` | R² approximately 0.997; MAE approximately 1.52e−5. |
| C3 | Scaled IDR and temporal max pooling | 10 | `train_debug.py`, `model/net_debug.py`, `evaluate_debug.py` | Confirmed structural learning; R² approximately 0.997. |
| D | Ten buildings, ten GMs; scaled IDR and max pooling | 100 | `train_debug.py`, `model/net_debug.py`, `evaluate_debug.py` | R² = 0.924; top-1/top-3 = 60%/100% on the memorization subset. |

Subset preparation: `build_debug_dataset.py` and its revised version `build_debug_dataset_updated.py`. Governing-GM ranking is not informative for C1–C3 because each building has only one candidate GM. Early metrics are historical rounded values; recover exact checkpoint metrics from saved outputs for the report.

### E–H: Generalization and ranking
| Run | Configuration | Training pairs | Primary script | Dev top-1 / top-3 | Key finding |
| --- | --- | ---: | --- | --- | --- |
| E | Evaluate frozen D on 48 unseen dev GMs | 100 (from D) | `evaluate_heldout_debug.py` | 40% / 50% | Partial generalization; no additional fitting. |
| F1 | Ten buildings, 20 training GMs | 200 | `train_generalization_debug.py` | 40% / 60% | Additional GMs improved shortlist coverage. |
| F-diverse | Response-diverse selection of 20 training GMs | 200 | `train_diverse_debug.py` | 10% / 60% | Diversity selection did not improve the selected checkpoint's top-1. |
| G0 | Building-grouped MSE control on diverse subset; ranking weight 0 | 200 | `train_ranking_diverse_debug.py` | 40% / 60% | Matched regression-only control. |
| G1 | Pairwise squared-hinge ranking loss; ranking weight 1 | 200 | `train_ranking_diverse_debug.py` | 40% / 60% | No improvement over G0 in top-1/top-3. |
| H0 | Early structural conditioning of LSTM and late feature fusion | 200 | `train_conditioned_debug.py` | 40% / 50% | No clear ranking improvement. |

`train_ranking_debug.py` is the related non-diverse ranking experiment implementation; the recorded G0/G1 runs above used `train_ranking_diverse_debug.py`.

### I: Physics-informed MLP
PGA and 5%-damped pseudo-spectral acceleration (PSa) provide explicit intensity measures. The MLP uses two hidden layers (64 and 32 ReLU units) and a positive Softplus output. The multi-period configuration evaluates PSa at 0.5, 0.75, 1, 1.25, 1.5 and 2 times the fundamental period T1.

| Run | Configuration | Training pairs | Primary script | Dev top-1 / top-3 | Key finding |
| --- | --- | ---: | --- | --- | --- |
| I1 | Analytical PGA and PSa(T1) ranking on ten buildings | No fitting | `audit_physics_debug.py`, `evaluate_spectral_debug.py` | PSa: 40% / 70% | Established physics-based screening baselines. |
| I2a | 40 structural features + PGA MLP | 200 | `train_spectral_mlp_debug.py` | 40% / 50% | Limited accuracy with PGA alone. |
| I2b | Add PSa(T1) | 200 | `train_spectral_mlp_debug.py` | 40% / 80% | Improved regression and shortlist coverage. |
| I2c | Expand to 144 training GMs for ten buildings | 1,440 | `train_spectral_expanded_debug.py` | 40% / 80% | R² = 0.943; more data improved regression. |
| I2d | Full Guan training partition, single-period MLP | 89,423 | `train_spectral_full_debug.py` | 53.95% / 86.31% | First full-partition physics-informed MLP. |
| I3a | Single-period MLP with matched 47-slot input | 89,423 | `train_multiperiod_full_debug.py` | 54.27% / 85.51% | Control for multi-period ablation. |
| I3b | PGA and six PSa ordinates | 89,423 | `train_multiperiod_full_debug.py` | 50.89% / 88.41% | Better shortlist coverage, lower exact identification. |

The I2c script's original docstring uses the label I3; the table follows the report's iteration numbering.

### J: Expanded structural inputs and hybrid architecture
All J runs use 89,423 valid training pairs from 621 buildings and 144 unique training GMs. J1 expands the 40-feature representation (including T1) to 44 by adding X/Y bay counts and floor/roof dead loads.

| Run | Configuration | Primary script | Dev top-1 / top-3 | Key finding |
| --- | --- | --- | --- | --- |
| J1 (40-single) | 40 structural features + PGA + PSa(T1) | `train_expanded_structural_debug.py` | 53.95% / 84.54% | Single-period control. |
| J1 (40-multi) | 40 structural features + PGA + six PSa ordinates | `train_expanded_structural_debug.py` | 53.62% / 88.24% | Better top-3 coverage. |
| J1 (44-single) | 44 structural features + PGA + PSa(T1) | `train_expanded_structural_debug.py` | 56.68% / 86.47% | Selected MLP initialization for J3a. |
| J1 (44-multi) | 44 structural features + PGA + six PSa ordinates | `train_expanded_structural_debug.py` | 49.60% / 90.66% | Higher top-3, lower top-1. |
| J2 | Raw GM LSTM + 44 structural features; no explicit intensity measures | `train_raw_hybrid_debug.py` (`--mode raw`) | 33.01% / 64.90% | Raw histories alone were insufficient. |
| J3a (initial) | Pretrained J1 plus raw GM encoder; 10 epochs | `train_raw_hybrid_debug.py` | 56.68% / 86.47% | Best checkpoint remained at initialization. |
| J3a (control) | Continue pretrained MLP for 300 epochs without raw GM features | `train_raw_hybrid_debug.py` | 56.68% / 86.47% | Additional MLP training alone did not improve selected top-1. |
| **J3a (hybrid)** | Pretrained J1 + 64-unit LSTM, max pooling, grouped GM batches; 300 epochs | `train_raw_hybrid_debug.py` | **66.99% / 95.01%** | Selected epoch 235; R² = 0.948; basis for final multisource model. |
| J4 (λ=0) | J3a fine-tuning, MSE-only control | `train_hybrid_ranking_debug.py` | 66.99% / 95.01% | Best checkpoint at epoch 0. |
| J4 (λ=1) | J3a fine-tuning with ranking loss | `train_hybrid_ranking_debug.py` | 66.99% / 95.01% | Best checkpoint at epoch 0. |
| J4 (λ=5) | Stronger ranking loss | `train_hybrid_ranking_debug.py` | 66.99% / 95.01% | Best checkpoint at epoch 0; no benefit from additional ranking loss. |

J3 and J3a refer to the same Guan-only hybrid development series. Four consecutive processed acceleration samples are packed into each recurrent input, and each unique GM is encoded once per batch and shared across buildings. All valid response labels contribute to the loss. The single-period hybrid has 110 active features (44 structural + 2 intensity measures + 64 learned GM features), with 115 allocated fusion slots including five inactive spectral slots. It uses Adam (learning rate 0.0003), scaled IDR MSE, four GMs per batch and 36 optimizer updates per epoch. The selected architecture has 27,201 trainable parameters.

### K: Building holdout, final Guan test and error analysis
| Run | Configuration | Primary script | Top-1 / top-3 | Key finding |
| --- | --- | --- | --- | --- |
| K1 (MLP) | Train on 497 buildings, hold out 124; evaluate on seen-building dev GMs | `train_unseen_buildings_debug.py` | 53.92% / 89.94% | Building-held-out MLP baseline. |
| K1 (control) | Continue MLP without raw GM branch | `train_unseen_buildings_debug.py` | 55.13% / 89.34% | Matched control. |
| K1 (hybrid) | Retrain hybrid on 71,567 fitting pairs; seen-building dev evaluation | `train_unseen_buildings_debug.py` | 67.00% / 92.76% | Hybrid improves development ranking. |
| K1a | 124 unseen buildings, 144 seen GMs | `train_unseen_buildings_debug.py` | 75.00% / 95.16% | Generalization to held-out buildings. |
| K1b | 124 unseen buildings, 48 dev GMs | `train_unseen_buildings_debug.py` | 65.32% / 94.35% | Joint building/GM holdout within Guan. |
| K2a | Frozen J3a; all 621 buildings, 48 final test GMs | `evaluate_final_test_debug.py` | 38.97% / 78.26% | R² = 0.912; lower top-1 than PGA (43.32%). |
| K2b | Frozen K1; 497 seen buildings, 48 final test GMs | `evaluate_final_test_debug.py` | 33.00% / 65.59% | Difficult unseen GM generalization. |
| K2c | Frozen K1; 124 unseen buildings, 48 final test GMs | `evaluate_final_test_debug.py` | 44.35% / 66.94% | R² = 0.898; lower top-1 than PGA (47.58%). |
| K3 | Diagnostic analysis of frozen dev and test predictions | `analyze_final_test_debug.py` | Not a training run | Identified GM81/GM80 underprediction, GM100 overselection and a weakness for T1 in [1.75, 2.25) s. |

K1 is a retrospective within-Guan building holdout, not independent external validation. K2's test labels have been examined; subsequent changes motivated by K2/K3 require a fresh independent evaluation for a new final-test claim. These are historical Guan-only results, not final multisource test results.
