# Define node displacement recorders


cd	$baseDir/$dataDir/NodeDisplacements

recorder	Node	-file	NodeDispLevel1.out	-time	-node	1110	2110	3110	4110	5110	6110	-dof	1	disp;
recorder	Node	-file	NodeDispLevel2.out	-time	-node	1211	2211	3211	4211	5211	6211	-dof	1	disp;
