# Define base node reaction recorders


cd	$baseDir/$dataDir/BaseReactions

# Vertical reactions
recorder	Node	-file	VerticalReactions.out	-time	-node	1110	2110	31	-dof	2	reaction;

# X-Direction reactions
recorder	Node	-file	XReactions.out	-time	-node	1110	2110	31	-dof	1	reaction;

