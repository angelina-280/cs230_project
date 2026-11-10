# Define global beam force recorders


cd	$baseDir/$dataDir/GlobalBeamForces

# X-Direction beam element global force recorders
recorder	Element	-file	GlobalXBeamForcesLevel2.out	-time	-ele	2121221	2221321	2321421	2421521	2521621	force
