<<<<<<< HEAD
###########################################################################################################
# Developed by XINGQUAN GUAN, University of California, Los Angeles, 2020                                 #
# Research Project PI: Prof. Henry Burton                                                                 #
# You are welcome to use this database and feel free to email: guanxingquan@ucla.edu with any concerns.   #
###########################################################################################################

Folder and file explanations:

AllBuildingID.csv: 
This file includes IDs for all 621 buildings. Note that the ID is not consecutive.

SubgroupBuildingID.csv: 
This file includes IDs for a subgroup of 100 buildings (from 621 buildings).

DesignSummary.csv:
This file has a brief introduction about the geometric configuration for each building.

BuildingDesign: 
This folder includes 621 subfolders which are named using Building IDs. Each subfolder includes a set of .csv files which store the design information.
Note that the design story drift is based purely elastic analysis. To compare with the design limit (which is 2% by default), the design story drifts should multiply with 5.5 and 1.1. 
5.5 is to account for the Cd factor, 1.1 is to account for the reduced beam section effects

ElasticModels:
This folder includes 621 subfolders and each subfolder stores a set of .tcl files. These files could be compiled by OpenSees for linear elastic analysis, which was used for deisgn purpose.
Before running analysis for each building model, please copy the files under "BaselineFiles" folder to the building model folder.

GroundMotion:
This folder includes two batches of ground motion. The first one is the 240 ground motions selected by Miranda and the second batch is three groups of site-specific ground motions.

NonlinearStructuralModels:
This folder includes 621 subfolders and each subfolder stores the nonlinear structural model for each building.
Before running analysis for each building model, please copy the files under "BaselineFiles" folder to the building model folder.

StructuralResponses:
=======
###########################################################################################################
# Developed by XINGQUAN GUAN, University of California, Los Angeles, 2020                                 #
# Research Project PI: Prof. Henry Burton                                                                 #
# You are welcome to use this database and feel free to email: guanxingquan@ucla.edu with any concerns.   #
###########################################################################################################

Folder and file explanations:

AllBuildingID.csv: 
This file includes IDs for all 621 buildings. Note that the ID is not consecutive.

SubgroupBuildingID.csv: 
This file includes IDs for a subgroup of 100 buildings (from 621 buildings).

DesignSummary.csv:
This file has a brief introduction about the geometric configuration for each building.

BuildingDesign: 
This folder includes 621 subfolders which are named using Building IDs. Each subfolder includes a set of .csv files which store the design information.
Note that the design story drift is based purely elastic analysis. To compare with the design limit (which is 2% by default), the design story drifts should multiply with 5.5 and 1.1. 
5.5 is to account for the Cd factor, 1.1 is to account for the reduced beam section effects

ElasticModels:
This folder includes 621 subfolders and each subfolder stores a set of .tcl files. These files could be compiled by OpenSees for linear elastic analysis, which was used for deisgn purpose.
Before running analysis for each building model, please copy the files under "BaselineFiles" folder to the building model folder.

GroundMotion:
This folder includes two batches of ground motion. The first one is the 240 ground motions selected by Miranda and the second batch is three groups of site-specific ground motions.

NonlinearStructuralModels:
This folder includes 621 subfolders and each subfolder stores the nonlinear structural model for each building.
Before running analysis for each building model, please copy the files under "BaselineFiles" folder to the building model folder.

StructuralResponses:
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
The EDPs of 621 SMRFs subjected to 240 ground motions and the EDPs of a subgroup of 100 SMRFs subjected to three groups of site-specific ground motions