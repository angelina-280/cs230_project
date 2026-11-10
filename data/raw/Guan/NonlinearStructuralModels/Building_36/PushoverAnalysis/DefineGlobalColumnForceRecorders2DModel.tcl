# Define global column force recorders


cd	$baseDir/$dataDir/GlobalBeamForces

# Column element global force recorders
recorder	Element	-file	GlobalColumnForcesStory1.out	-time	-ele	3111121	3211221	force;

