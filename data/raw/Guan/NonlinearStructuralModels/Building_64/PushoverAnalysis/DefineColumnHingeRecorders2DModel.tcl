<<<<<<< HEAD
# Define column hinge force-deformation recorders


cd	$baseDir/$dataDir/ColumnHingeMoment

# Column hinge element force recorders
recorder	Element	-file	ColumnHingeForcesStory1.out	-time	-ele	6111014	6121216	6211014	6221216	force;

cd	$baseDir/$dataDir/ColumnHingeDeformations

# Column hinge element deformation recorders
recorder	Element	-file	ColumnHingeForcesStory1.out	-time	-ele	6111014	6121216	6211014	6221216	deformation;
=======
# Define column hinge force-deformation recorders


cd	$baseDir/$dataDir/ColumnHingeMoment

# Column hinge element force recorders
recorder	Element	-file	ColumnHingeForcesStory1.out	-time	-ele	6111014	6121216	6211014	6221216	force;

cd	$baseDir/$dataDir/ColumnHingeDeformations

# Column hinge element deformation recorders
recorder	Element	-file	ColumnHingeForcesStory1.out	-time	-ele	6111014	6121216	6211014	6221216	deformation;
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
