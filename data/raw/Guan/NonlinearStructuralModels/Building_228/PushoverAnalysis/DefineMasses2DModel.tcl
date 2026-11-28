<<<<<<< HEAD
# This file will be used to define all nodal masses 

# Define floor weights and each nodal mass 
set	Floor2Weight	1800.00; 
set	Floor3Weight	1800.00; 
set	Floor4Weight	1800.00; 
set	Floor5Weight	1800.00; 
set	Floor6Weight	1518.75; 
set	FrameTributaryMassRatio	0.5; 
set	TotalNodesPerFloor	7; 
set	NodalMassFloor2	[expr $Floor2Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 
set	NodalMassFloor3	[expr $Floor3Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 
set	NodalMassFloor4	[expr $Floor4Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 
set	NodalMassFloor5	[expr $Floor5Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 
set	NodalMassFloor6	[expr $Floor6Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 


# Level2 
mass	1211	$NodalMassFloor2	$Negligible	$Negligible 
mass	2211	$NodalMassFloor2	$Negligible	$Negligible 
mass	3211	$NodalMassFloor2	$Negligible	$Negligible 
mass	4211	$NodalMassFloor2	$Negligible	$Negligible 
mass	5211	$NodalMassFloor2	$Negligible	$Negligible 
mass	6211	$NodalMassFloor2	$Negligible	$Negligible 
mass	72	$NodalMassFloor2	$Negligible	$Negligible 

# Level3 
mass	1311	$NodalMassFloor3	$Negligible	$Negligible 
mass	2311	$NodalMassFloor3	$Negligible	$Negligible 
mass	3311	$NodalMassFloor3	$Negligible	$Negligible 
mass	4311	$NodalMassFloor3	$Negligible	$Negligible 
mass	5311	$NodalMassFloor3	$Negligible	$Negligible 
mass	6311	$NodalMassFloor3	$Negligible	$Negligible 
mass	73	$NodalMassFloor3	$Negligible	$Negligible 

# Level4 
mass	1411	$NodalMassFloor4	$Negligible	$Negligible 
mass	2411	$NodalMassFloor4	$Negligible	$Negligible 
mass	3411	$NodalMassFloor4	$Negligible	$Negligible 
mass	4411	$NodalMassFloor4	$Negligible	$Negligible 
mass	5411	$NodalMassFloor4	$Negligible	$Negligible 
mass	6411	$NodalMassFloor4	$Negligible	$Negligible 
mass	74	$NodalMassFloor4	$Negligible	$Negligible 

# Level5 
mass	1511	$NodalMassFloor5	$Negligible	$Negligible 
mass	2511	$NodalMassFloor5	$Negligible	$Negligible 
mass	3511	$NodalMassFloor5	$Negligible	$Negligible 
mass	4511	$NodalMassFloor5	$Negligible	$Negligible 
mass	5511	$NodalMassFloor5	$Negligible	$Negligible 
mass	6511	$NodalMassFloor5	$Negligible	$Negligible 
mass	75	$NodalMassFloor5	$Negligible	$Negligible 

# Level6 
mass	1611	$NodalMassFloor6	$Negligible	$Negligible 
mass	2611	$NodalMassFloor6	$Negligible	$Negligible 
mass	3611	$NodalMassFloor6	$Negligible	$Negligible 
mass	4611	$NodalMassFloor6	$Negligible	$Negligible 
mass	5611	$NodalMassFloor6	$Negligible	$Negligible 
mass	6611	$NodalMassFloor6	$Negligible	$Negligible 
mass	76	$NodalMassFloor6	$Negligible	$Negligible 

=======
# This file will be used to define all nodal masses 

# Define floor weights and each nodal mass 
set	Floor2Weight	1800.00; 
set	Floor3Weight	1800.00; 
set	Floor4Weight	1800.00; 
set	Floor5Weight	1800.00; 
set	Floor6Weight	1518.75; 
set	FrameTributaryMassRatio	0.5; 
set	TotalNodesPerFloor	7; 
set	NodalMassFloor2	[expr $Floor2Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 
set	NodalMassFloor3	[expr $Floor3Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 
set	NodalMassFloor4	[expr $Floor4Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 
set	NodalMassFloor5	[expr $Floor5Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 
set	NodalMassFloor6	[expr $Floor6Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 


# Level2 
mass	1211	$NodalMassFloor2	$Negligible	$Negligible 
mass	2211	$NodalMassFloor2	$Negligible	$Negligible 
mass	3211	$NodalMassFloor2	$Negligible	$Negligible 
mass	4211	$NodalMassFloor2	$Negligible	$Negligible 
mass	5211	$NodalMassFloor2	$Negligible	$Negligible 
mass	6211	$NodalMassFloor2	$Negligible	$Negligible 
mass	72	$NodalMassFloor2	$Negligible	$Negligible 

# Level3 
mass	1311	$NodalMassFloor3	$Negligible	$Negligible 
mass	2311	$NodalMassFloor3	$Negligible	$Negligible 
mass	3311	$NodalMassFloor3	$Negligible	$Negligible 
mass	4311	$NodalMassFloor3	$Negligible	$Negligible 
mass	5311	$NodalMassFloor3	$Negligible	$Negligible 
mass	6311	$NodalMassFloor3	$Negligible	$Negligible 
mass	73	$NodalMassFloor3	$Negligible	$Negligible 

# Level4 
mass	1411	$NodalMassFloor4	$Negligible	$Negligible 
mass	2411	$NodalMassFloor4	$Negligible	$Negligible 
mass	3411	$NodalMassFloor4	$Negligible	$Negligible 
mass	4411	$NodalMassFloor4	$Negligible	$Negligible 
mass	5411	$NodalMassFloor4	$Negligible	$Negligible 
mass	6411	$NodalMassFloor4	$Negligible	$Negligible 
mass	74	$NodalMassFloor4	$Negligible	$Negligible 

# Level5 
mass	1511	$NodalMassFloor5	$Negligible	$Negligible 
mass	2511	$NodalMassFloor5	$Negligible	$Negligible 
mass	3511	$NodalMassFloor5	$Negligible	$Negligible 
mass	4511	$NodalMassFloor5	$Negligible	$Negligible 
mass	5511	$NodalMassFloor5	$Negligible	$Negligible 
mass	6511	$NodalMassFloor5	$Negligible	$Negligible 
mass	75	$NodalMassFloor5	$Negligible	$Negligible 

# Level6 
mass	1611	$NodalMassFloor6	$Negligible	$Negligible 
mass	2611	$NodalMassFloor6	$Negligible	$Negligible 
mass	3611	$NodalMassFloor6	$Negligible	$Negligible 
mass	4611	$NodalMassFloor6	$Negligible	$Negligible 
mass	5611	$NodalMassFloor6	$Negligible	$Negligible 
mass	6611	$NodalMassFloor6	$Negligible	$Negligible 
mass	76	$NodalMassFloor6	$Negligible	$Negligible 

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Nodal mass defined"