<<<<<<< HEAD
# This file will be used to define beam elements 


# Define beam section sizes 
set	BeamLevel2	[SectionProperty W27X178];
set	BeamLevel3	[SectionProperty W27X178];
set	BeamLevel4	[SectionProperty W21X201];
set	BeamLevel5	[SectionProperty W27X114];
set	BeamLevel6	[SectionProperty W27X114];


# Define beams 
# Level2
element	elasticBeamColumn	2121221	1215	2213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2221321	2215	3213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2321421	3215	4213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2421521	4215	5213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2521621	5215	6213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	truss	262172	6211	72	$AreaRigid	$TrussMatID; 

# Level3
element	elasticBeamColumn	2131231	1315	2313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2231331	2315	3313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2331431	3315	4313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2431531	4315	5313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2531631	5315	6313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	truss	263173	6311	73	$AreaRigid	$TrussMatID; 

# Level4
element	elasticBeamColumn	2141241	1415	2413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2241341	2415	3413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2341441	3415	4413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2441541	4415	5413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2541641	5415	6413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	truss	264174	6411	74	$AreaRigid	$TrussMatID; 

# Level5
element	elasticBeamColumn	2151251	1515	2513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2251351	2515	3513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2351451	3515	4513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2451551	4515	5513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2551651	5515	6513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	truss	265175	6511	75	$AreaRigid	$TrussMatID; 

# Level6
element	elasticBeamColumn	2161261	1615	2613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2261361	2615	3613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2361461	3615	4613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2461561	4615	5613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2561661	5615	6613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	truss	266176	6611	76	$AreaRigid	$TrussMatID; 

=======
# This file will be used to define beam elements 


# Define beam section sizes 
set	BeamLevel2	[SectionProperty W27X178];
set	BeamLevel3	[SectionProperty W27X178];
set	BeamLevel4	[SectionProperty W21X201];
set	BeamLevel5	[SectionProperty W27X114];
set	BeamLevel6	[SectionProperty W27X114];


# Define beams 
# Level2
element	elasticBeamColumn	2121221	1215	2213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2221321	2215	3213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2321421	3215	4213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2421521	4215	5213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2521621	5215	6213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	truss	262172	6211	72	$AreaRigid	$TrussMatID; 

# Level3
element	elasticBeamColumn	2131231	1315	2313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2231331	2315	3313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2331431	3315	4313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2431531	4315	5313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2531631	5315	6313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	truss	263173	6311	73	$AreaRigid	$TrussMatID; 

# Level4
element	elasticBeamColumn	2141241	1415	2413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2241341	2415	3413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2341441	3415	4413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2441541	4415	5413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2541641	5415	6413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	truss	264174	6411	74	$AreaRigid	$TrussMatID; 

# Level5
element	elasticBeamColumn	2151251	1515	2513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2251351	2515	3513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2351451	3515	4513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2451551	4515	5513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2551651	5515	6513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	truss	265175	6511	75	$AreaRigid	$TrussMatID; 

# Level6
element	elasticBeamColumn	2161261	1615	2613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2261361	2615	3613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2361461	3615	4613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2461561	4615	5613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2561661	5615	6613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	truss	266176	6611	76	$AreaRigid	$TrussMatID; 

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Beams defined"