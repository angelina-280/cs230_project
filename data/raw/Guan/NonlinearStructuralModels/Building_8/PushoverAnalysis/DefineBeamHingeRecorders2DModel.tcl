<<<<<<< HEAD
# Define beam hinge force-deformation recorders


cd	$baseDir/$dataDir/BeamHingeMoment

# X-Direction beam hinge element force recorders
recorder	Element	-file	BeamHingeForcesLevel2.out	-time	-ele	7121115	7220913	7221115	7320913	7321115	7420913	7421115	7520913	7521115	7620913	force;

cd	$baseDir/$dataDir/BeamHingeDeformations

# X-Direction beam hinge deformation recorders
recorder	Element	-file	BeamHingeForcesLevel2.out	-time	-ele	7121115	7220913	7221115	7320913	7321115	7420913	7421115	7520913	7521115	7620913	deformation;

=======
# Define beam hinge force-deformation recorders


cd	$baseDir/$dataDir/BeamHingeMoment

# X-Direction beam hinge element force recorders
recorder	Element	-file	BeamHingeForcesLevel2.out	-time	-ele	7121115	7220913	7221115	7320913	7321115	7420913	7421115	7520913	7521115	7620913	force;

cd	$baseDir/$dataDir/BeamHingeDeformations

# X-Direction beam hinge deformation recorders
recorder	Element	-file	BeamHingeForcesLevel2.out	-time	-ele	7121115	7220913	7221115	7320913	7321115	7420913	7421115	7520913	7521115	7620913	deformation;

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
