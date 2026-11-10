# Define node displacement recorders


cd	$baseDir/$dataDir/NodeDisplacements

recorder	Node	-file	NodeDispLevel1.out	-time	-node	1110	2110	-dof	1	disp;
recorder	Node	-file	NodeDispLevel2.out	-time	-node	1211	2211	-dof	1	disp;
