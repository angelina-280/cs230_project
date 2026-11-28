<<<<<<< HEAD
# This file will be used to define beam elements 


# Define beam section sizes 
set	BeamLevel2	[SectionProperty W36X247];
set	BeamLevel3	[SectionProperty W36X247];
set	BeamLevel4	[SectionProperty W36X247];
set	BeamLevel5	[SectionProperty W36X247];
set	BeamLevel6	[SectionProperty W36X247];
set	BeamLevel7	[SectionProperty W36X247];
set	BeamLevel8	[SectionProperty W36X247];
set	BeamLevel9	[SectionProperty W36X247];
set	BeamLevel10	[SectionProperty W36X247];
set	BeamLevel11	[SectionProperty W36X247];
set	BeamLevel12	[SectionProperty W36X247];
set	BeamLevel13	[SectionProperty W36X247];
set	BeamLevel14	[SectionProperty W36X247];
set	BeamLevel15	[SectionProperty W36X247];
set	BeamLevel16	[SectionProperty W36X247];
set	BeamLevel17	[SectionProperty W36X247];
set	BeamLevel18	[SectionProperty W36X247];
set	BeamLevel19	[SectionProperty W36X247];
set	BeamLevel20	[SectionProperty W30X191];


# Define beams 
# Level2
element	elasticBeamColumn	2121221	1215	2213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2221321	2215	3213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2321421	3215	4213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	truss	242152	4211	52	$AreaRigid	$TrussMatID; 

# Level3
element	elasticBeamColumn	2131231	1315	2313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2231331	2315	3313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2331431	3315	4313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	truss	243153	4311	53	$AreaRigid	$TrussMatID; 

# Level4
element	elasticBeamColumn	2141241	1415	2413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2241341	2415	3413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2341441	3415	4413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	truss	244154	4411	54	$AreaRigid	$TrussMatID; 

# Level5
element	elasticBeamColumn	2151251	1515	2513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2251351	2515	3513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2351451	3515	4513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	truss	245155	4511	55	$AreaRigid	$TrussMatID; 

# Level6
element	elasticBeamColumn	2161261	1615	2613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2261361	2615	3613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2361461	3615	4613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	truss	246156	4611	56	$AreaRigid	$TrussMatID; 

# Level7
element	elasticBeamColumn	2171271	1715	2713	[lindex $BeamLevel7 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel7 6]]	$LinearTransf; 
element	elasticBeamColumn	2271371	2715	3713	[lindex $BeamLevel7 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel7 6]]	$LinearTransf; 
element	elasticBeamColumn	2371471	3715	4713	[lindex $BeamLevel7 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel7 6]]	$LinearTransf; 
element	truss	247157	4711	57	$AreaRigid	$TrussMatID; 

# Level8
element	elasticBeamColumn	2181281	1815	2813	[lindex $BeamLevel8 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel8 6]]	$LinearTransf; 
element	elasticBeamColumn	2281381	2815	3813	[lindex $BeamLevel8 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel8 6]]	$LinearTransf; 
element	elasticBeamColumn	2381481	3815	4813	[lindex $BeamLevel8 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel8 6]]	$LinearTransf; 
element	truss	248158	4811	58	$AreaRigid	$TrussMatID; 

# Level9
element	elasticBeamColumn	2191291	1915	2913	[lindex $BeamLevel9 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel9 6]]	$LinearTransf; 
element	elasticBeamColumn	2291391	2915	3913	[lindex $BeamLevel9 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel9 6]]	$LinearTransf; 
element	elasticBeamColumn	2391491	3915	4913	[lindex $BeamLevel9 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel9 6]]	$LinearTransf; 
element	truss	249159	4911	59	$AreaRigid	$TrussMatID; 

# Level10
element	elasticBeamColumn	211012101	11015	21013	[lindex $BeamLevel10 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel10 6]]	$LinearTransf; 
element	elasticBeamColumn	221013101	21015	31013	[lindex $BeamLevel10 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel10 6]]	$LinearTransf; 
element	elasticBeamColumn	231014101	31015	41013	[lindex $BeamLevel10 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel10 6]]	$LinearTransf; 
element	truss	24101510	41011	510	$AreaRigid	$TrussMatID; 

# Level11
element	elasticBeamColumn	211112111	11115	21113	[lindex $BeamLevel11 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel11 6]]	$LinearTransf; 
element	elasticBeamColumn	221113111	21115	31113	[lindex $BeamLevel11 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel11 6]]	$LinearTransf; 
element	elasticBeamColumn	231114111	31115	41113	[lindex $BeamLevel11 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel11 6]]	$LinearTransf; 
element	truss	24111511	41111	511	$AreaRigid	$TrussMatID; 

# Level12
element	elasticBeamColumn	211212121	11215	21213	[lindex $BeamLevel12 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel12 6]]	$LinearTransf; 
element	elasticBeamColumn	221213121	21215	31213	[lindex $BeamLevel12 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel12 6]]	$LinearTransf; 
element	elasticBeamColumn	231214121	31215	41213	[lindex $BeamLevel12 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel12 6]]	$LinearTransf; 
element	truss	24121512	41211	512	$AreaRigid	$TrussMatID; 

# Level13
element	elasticBeamColumn	211312131	11315	21313	[lindex $BeamLevel13 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel13 6]]	$LinearTransf; 
element	elasticBeamColumn	221313131	21315	31313	[lindex $BeamLevel13 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel13 6]]	$LinearTransf; 
element	elasticBeamColumn	231314131	31315	41313	[lindex $BeamLevel13 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel13 6]]	$LinearTransf; 
element	truss	24131513	41311	513	$AreaRigid	$TrussMatID; 

# Level14
element	elasticBeamColumn	211412141	11415	21413	[lindex $BeamLevel14 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel14 6]]	$LinearTransf; 
element	elasticBeamColumn	221413141	21415	31413	[lindex $BeamLevel14 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel14 6]]	$LinearTransf; 
element	elasticBeamColumn	231414141	31415	41413	[lindex $BeamLevel14 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel14 6]]	$LinearTransf; 
element	truss	24141514	41411	514	$AreaRigid	$TrussMatID; 

# Level15
element	elasticBeamColumn	211512151	11515	21513	[lindex $BeamLevel15 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel15 6]]	$LinearTransf; 
element	elasticBeamColumn	221513151	21515	31513	[lindex $BeamLevel15 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel15 6]]	$LinearTransf; 
element	elasticBeamColumn	231514151	31515	41513	[lindex $BeamLevel15 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel15 6]]	$LinearTransf; 
element	truss	24151515	41511	515	$AreaRigid	$TrussMatID; 

# Level16
element	elasticBeamColumn	211612161	11615	21613	[lindex $BeamLevel16 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel16 6]]	$LinearTransf; 
element	elasticBeamColumn	221613161	21615	31613	[lindex $BeamLevel16 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel16 6]]	$LinearTransf; 
element	elasticBeamColumn	231614161	31615	41613	[lindex $BeamLevel16 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel16 6]]	$LinearTransf; 
element	truss	24161516	41611	516	$AreaRigid	$TrussMatID; 

# Level17
element	elasticBeamColumn	211712171	11715	21713	[lindex $BeamLevel17 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel17 6]]	$LinearTransf; 
element	elasticBeamColumn	221713171	21715	31713	[lindex $BeamLevel17 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel17 6]]	$LinearTransf; 
element	elasticBeamColumn	231714171	31715	41713	[lindex $BeamLevel17 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel17 6]]	$LinearTransf; 
element	truss	24171517	41711	517	$AreaRigid	$TrussMatID; 

# Level18
element	elasticBeamColumn	211812181	11815	21813	[lindex $BeamLevel18 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel18 6]]	$LinearTransf; 
element	elasticBeamColumn	221813181	21815	31813	[lindex $BeamLevel18 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel18 6]]	$LinearTransf; 
element	elasticBeamColumn	231814181	31815	41813	[lindex $BeamLevel18 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel18 6]]	$LinearTransf; 
element	truss	24181518	41811	518	$AreaRigid	$TrussMatID; 

# Level19
element	elasticBeamColumn	211912191	11915	21913	[lindex $BeamLevel19 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel19 6]]	$LinearTransf; 
element	elasticBeamColumn	221913191	21915	31913	[lindex $BeamLevel19 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel19 6]]	$LinearTransf; 
element	elasticBeamColumn	231914191	31915	41913	[lindex $BeamLevel19 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel19 6]]	$LinearTransf; 
element	truss	24191519	41911	519	$AreaRigid	$TrussMatID; 

# Level20
element	elasticBeamColumn	212012201	12015	22013	[lindex $BeamLevel20 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel20 6]]	$LinearTransf; 
element	elasticBeamColumn	222013201	22015	32013	[lindex $BeamLevel20 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel20 6]]	$LinearTransf; 
element	elasticBeamColumn	232014201	32015	42013	[lindex $BeamLevel20 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel20 6]]	$LinearTransf; 
element	truss	24201520	42011	520	$AreaRigid	$TrussMatID; 

=======
# This file will be used to define beam elements 


# Define beam section sizes 
set	BeamLevel2	[SectionProperty W36X247];
set	BeamLevel3	[SectionProperty W36X247];
set	BeamLevel4	[SectionProperty W36X247];
set	BeamLevel5	[SectionProperty W36X247];
set	BeamLevel6	[SectionProperty W36X247];
set	BeamLevel7	[SectionProperty W36X247];
set	BeamLevel8	[SectionProperty W36X247];
set	BeamLevel9	[SectionProperty W36X247];
set	BeamLevel10	[SectionProperty W36X247];
set	BeamLevel11	[SectionProperty W36X247];
set	BeamLevel12	[SectionProperty W36X247];
set	BeamLevel13	[SectionProperty W36X247];
set	BeamLevel14	[SectionProperty W36X247];
set	BeamLevel15	[SectionProperty W36X247];
set	BeamLevel16	[SectionProperty W36X247];
set	BeamLevel17	[SectionProperty W36X247];
set	BeamLevel18	[SectionProperty W36X247];
set	BeamLevel19	[SectionProperty W36X247];
set	BeamLevel20	[SectionProperty W30X191];


# Define beams 
# Level2
element	elasticBeamColumn	2121221	1215	2213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2221321	2215	3213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	elasticBeamColumn	2321421	3215	4213	[lindex $BeamLevel2 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel2 6]]	$LinearTransf; 
element	truss	242152	4211	52	$AreaRigid	$TrussMatID; 

# Level3
element	elasticBeamColumn	2131231	1315	2313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2231331	2315	3313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	elasticBeamColumn	2331431	3315	4313	[lindex $BeamLevel3 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel3 6]]	$LinearTransf; 
element	truss	243153	4311	53	$AreaRigid	$TrussMatID; 

# Level4
element	elasticBeamColumn	2141241	1415	2413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2241341	2415	3413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	elasticBeamColumn	2341441	3415	4413	[lindex $BeamLevel4 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel4 6]]	$LinearTransf; 
element	truss	244154	4411	54	$AreaRigid	$TrussMatID; 

# Level5
element	elasticBeamColumn	2151251	1515	2513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2251351	2515	3513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	elasticBeamColumn	2351451	3515	4513	[lindex $BeamLevel5 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel5 6]]	$LinearTransf; 
element	truss	245155	4511	55	$AreaRigid	$TrussMatID; 

# Level6
element	elasticBeamColumn	2161261	1615	2613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2261361	2615	3613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	elasticBeamColumn	2361461	3615	4613	[lindex $BeamLevel6 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel6 6]]	$LinearTransf; 
element	truss	246156	4611	56	$AreaRigid	$TrussMatID; 

# Level7
element	elasticBeamColumn	2171271	1715	2713	[lindex $BeamLevel7 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel7 6]]	$LinearTransf; 
element	elasticBeamColumn	2271371	2715	3713	[lindex $BeamLevel7 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel7 6]]	$LinearTransf; 
element	elasticBeamColumn	2371471	3715	4713	[lindex $BeamLevel7 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel7 6]]	$LinearTransf; 
element	truss	247157	4711	57	$AreaRigid	$TrussMatID; 

# Level8
element	elasticBeamColumn	2181281	1815	2813	[lindex $BeamLevel8 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel8 6]]	$LinearTransf; 
element	elasticBeamColumn	2281381	2815	3813	[lindex $BeamLevel8 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel8 6]]	$LinearTransf; 
element	elasticBeamColumn	2381481	3815	4813	[lindex $BeamLevel8 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel8 6]]	$LinearTransf; 
element	truss	248158	4811	58	$AreaRigid	$TrussMatID; 

# Level9
element	elasticBeamColumn	2191291	1915	2913	[lindex $BeamLevel9 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel9 6]]	$LinearTransf; 
element	elasticBeamColumn	2291391	2915	3913	[lindex $BeamLevel9 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel9 6]]	$LinearTransf; 
element	elasticBeamColumn	2391491	3915	4913	[lindex $BeamLevel9 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel9 6]]	$LinearTransf; 
element	truss	249159	4911	59	$AreaRigid	$TrussMatID; 

# Level10
element	elasticBeamColumn	211012101	11015	21013	[lindex $BeamLevel10 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel10 6]]	$LinearTransf; 
element	elasticBeamColumn	221013101	21015	31013	[lindex $BeamLevel10 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel10 6]]	$LinearTransf; 
element	elasticBeamColumn	231014101	31015	41013	[lindex $BeamLevel10 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel10 6]]	$LinearTransf; 
element	truss	24101510	41011	510	$AreaRigid	$TrussMatID; 

# Level11
element	elasticBeamColumn	211112111	11115	21113	[lindex $BeamLevel11 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel11 6]]	$LinearTransf; 
element	elasticBeamColumn	221113111	21115	31113	[lindex $BeamLevel11 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel11 6]]	$LinearTransf; 
element	elasticBeamColumn	231114111	31115	41113	[lindex $BeamLevel11 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel11 6]]	$LinearTransf; 
element	truss	24111511	41111	511	$AreaRigid	$TrussMatID; 

# Level12
element	elasticBeamColumn	211212121	11215	21213	[lindex $BeamLevel12 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel12 6]]	$LinearTransf; 
element	elasticBeamColumn	221213121	21215	31213	[lindex $BeamLevel12 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel12 6]]	$LinearTransf; 
element	elasticBeamColumn	231214121	31215	41213	[lindex $BeamLevel12 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel12 6]]	$LinearTransf; 
element	truss	24121512	41211	512	$AreaRigid	$TrussMatID; 

# Level13
element	elasticBeamColumn	211312131	11315	21313	[lindex $BeamLevel13 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel13 6]]	$LinearTransf; 
element	elasticBeamColumn	221313131	21315	31313	[lindex $BeamLevel13 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel13 6]]	$LinearTransf; 
element	elasticBeamColumn	231314131	31315	41313	[lindex $BeamLevel13 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel13 6]]	$LinearTransf; 
element	truss	24131513	41311	513	$AreaRigid	$TrussMatID; 

# Level14
element	elasticBeamColumn	211412141	11415	21413	[lindex $BeamLevel14 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel14 6]]	$LinearTransf; 
element	elasticBeamColumn	221413141	21415	31413	[lindex $BeamLevel14 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel14 6]]	$LinearTransf; 
element	elasticBeamColumn	231414141	31415	41413	[lindex $BeamLevel14 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel14 6]]	$LinearTransf; 
element	truss	24141514	41411	514	$AreaRigid	$TrussMatID; 

# Level15
element	elasticBeamColumn	211512151	11515	21513	[lindex $BeamLevel15 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel15 6]]	$LinearTransf; 
element	elasticBeamColumn	221513151	21515	31513	[lindex $BeamLevel15 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel15 6]]	$LinearTransf; 
element	elasticBeamColumn	231514151	31515	41513	[lindex $BeamLevel15 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel15 6]]	$LinearTransf; 
element	truss	24151515	41511	515	$AreaRigid	$TrussMatID; 

# Level16
element	elasticBeamColumn	211612161	11615	21613	[lindex $BeamLevel16 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel16 6]]	$LinearTransf; 
element	elasticBeamColumn	221613161	21615	31613	[lindex $BeamLevel16 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel16 6]]	$LinearTransf; 
element	elasticBeamColumn	231614161	31615	41613	[lindex $BeamLevel16 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel16 6]]	$LinearTransf; 
element	truss	24161516	41611	516	$AreaRigid	$TrussMatID; 

# Level17
element	elasticBeamColumn	211712171	11715	21713	[lindex $BeamLevel17 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel17 6]]	$LinearTransf; 
element	elasticBeamColumn	221713171	21715	31713	[lindex $BeamLevel17 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel17 6]]	$LinearTransf; 
element	elasticBeamColumn	231714171	31715	41713	[lindex $BeamLevel17 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel17 6]]	$LinearTransf; 
element	truss	24171517	41711	517	$AreaRigid	$TrussMatID; 

# Level18
element	elasticBeamColumn	211812181	11815	21813	[lindex $BeamLevel18 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel18 6]]	$LinearTransf; 
element	elasticBeamColumn	221813181	21815	31813	[lindex $BeamLevel18 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel18 6]]	$LinearTransf; 
element	elasticBeamColumn	231814181	31815	41813	[lindex $BeamLevel18 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel18 6]]	$LinearTransf; 
element	truss	24181518	41811	518	$AreaRigid	$TrussMatID; 

# Level19
element	elasticBeamColumn	211912191	11915	21913	[lindex $BeamLevel19 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel19 6]]	$LinearTransf; 
element	elasticBeamColumn	221913191	21915	31913	[lindex $BeamLevel19 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel19 6]]	$LinearTransf; 
element	elasticBeamColumn	231914191	31915	41913	[lindex $BeamLevel19 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel19 6]]	$LinearTransf; 
element	truss	24191519	41911	519	$AreaRigid	$TrussMatID; 

# Level20
element	elasticBeamColumn	212012201	12015	22013	[lindex $BeamLevel20 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel20 6]]	$LinearTransf; 
element	elasticBeamColumn	222013201	22015	32013	[lindex $BeamLevel20 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel20 6]]	$LinearTransf; 
element	elasticBeamColumn	232014201	32015	42013	[lindex $BeamLevel20 2]	$Es	[expr ($n+1.0)/$n*[lindex $BeamLevel20 6]]	$LinearTransf; 
element	truss	24201520	42011	520	$AreaRigid	$TrussMatID; 

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Beams defined"