<<<<<<< HEAD
# Define node acceleration recorders


cd $baseDir/$dataDir/EQ_$eqNumber/Scale_$scale/NodeAccelerations

recorder	Node	-file	NodeAccLevel1.out	-timeSeries	2	-time	-node	1110	2110	3110	4110	5110	6110	-dof	1	accel;
recorder	Node	-file	NodeAccLevel2.out	-timeSeries	2	-time	-node	1211	2211	3211	4211	5211	6211	-dof	1	accel;
=======
# Define node acceleration recorders


cd $baseDir/$dataDir/EQ_$eqNumber/Scale_$scale/NodeAccelerations

recorder	Node	-file	NodeAccLevel1.out	-timeSeries	2	-time	-node	1110	2110	3110	4110	5110	6110	-dof	1	accel;
recorder	Node	-file	NodeAccLevel2.out	-timeSeries	2	-time	-node	1211	2211	3211	4211	5211	6211	-dof	1	accel;
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
