<<<<<<< HEAD
# This file will be used to define all nodal masses 

# Define floor weights and each nodal mass 
set	Floor2Weight	1125.00; 
set	FrameTributaryMassRatio	0.5; 
set	TotalNodesPerFloor	7; 
set	NodalMassFloor2	[expr $Floor2Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 


# Level2 
mass	1211	$NodalMassFloor2	$Negligible	$Negligible 
mass	2211	$NodalMassFloor2	$Negligible	$Negligible 
mass	3211	$NodalMassFloor2	$Negligible	$Negligible 
mass	4211	$NodalMassFloor2	$Negligible	$Negligible 
mass	5211	$NodalMassFloor2	$Negligible	$Negligible 
mass	6211	$NodalMassFloor2	$Negligible	$Negligible 
mass	72	$NodalMassFloor2	$Negligible	$Negligible 

=======
# This file will be used to define all nodal masses 

# Define floor weights and each nodal mass 
set	Floor2Weight	1125.00; 
set	FrameTributaryMassRatio	0.5; 
set	TotalNodesPerFloor	7; 
set	NodalMassFloor2	[expr $Floor2Weight*$FrameTributaryMassRatio/$TotalNodesPerFloor/$g]; 


# Level2 
mass	1211	$NodalMassFloor2	$Negligible	$Negligible 
mass	2211	$NodalMassFloor2	$Negligible	$Negligible 
mass	3211	$NodalMassFloor2	$Negligible	$Negligible 
mass	4211	$NodalMassFloor2	$Negligible	$Negligible 
mass	5211	$NodalMassFloor2	$Negligible	$Negligible 
mass	6211	$NodalMassFloor2	$Negligible	$Negligible 
mass	72	$NodalMassFloor2	$Negligible	$Negligible 

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Nodal mass defined"