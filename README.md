# cs230_project

Two datasets are combined and used for the training pipeline, Guan and SMC. The data for Guan is contained within the data folder, sorted into processed and raw folders where the raw folders are downloaded from the internet. The web_scraping folder contains information pertaining to the SMC dataset. The build_cesmd_dataset.py is used to gather all of the ZIP folders associated with various buildings after the building parameters have been gathered and manually overviewed, as shown in SMC_building_parameters_combined_updated. The update is done using the update_periods.py in which fundamental periods are added to systems in which there is ample information to calculate an initial period using code methodologies. 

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

The files used in the iteration are in reference/Iterations