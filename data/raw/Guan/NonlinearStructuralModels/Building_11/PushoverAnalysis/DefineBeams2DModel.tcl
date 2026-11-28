<<<<<<< HEAD
# This file will be used to define beam elements 


# Define beam section sizes 
set	BeamLevel2	[SectionProperty W36X194];


# Define beams 
# Level2
element	elasticBeamColumn	2121221	1215	2213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	truss	222132	2211	32	$AreaRigid	$TrussMatID; 

=======
# This file will be used to define beam elements 


# Define beam section sizes 
set	BeamLevel2	[SectionProperty W36X194];


# Define beams 
# Level2
element	elasticBeamColumn	2121221	1215	2213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	truss	222132	2211	32	$AreaRigid	$TrussMatID; 

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Beams defined"