<<<<<<< HEAD
# This file will be used to define beam elements 


# Define beam section sizes 
set	BeamLevel2	[SectionProperty W36X232]; 
set	BeamLevel3	[SectionProperty W36X232]; 
set	BeamLevel4	[SectionProperty W36X232]; 
set	BeamLevel5	[SectionProperty W36X232]; 
set	BeamLevel6	[SectionProperty W36X232]; 
set	BeamLevel7	[SectionProperty W36X232]; 
set	BeamLevel8	[SectionProperty W36X232]; 
set	BeamLevel9	[SectionProperty W36X232]; 
set	BeamLevel10	[SectionProperty W36X232]; 
set	BeamLevel11	[SectionProperty W36X232]; 
set	BeamLevel12	[SectionProperty W36X232]; 
set	BeamLevel13	[SectionProperty W36X232]; 
set	BeamLevel14	[SectionProperty W36X232]; 
set	BeamLevel15	[SectionProperty W36X232]; 
set	BeamLevel16	[SectionProperty W36X232]; 
set	BeamLevel17	[SectionProperty W36X232]; 
set	BeamLevel18	[SectionProperty W36X232]; 
set	BeamLevel19	[SectionProperty W36X232]; 
set	BeamLevel20	[SectionProperty W36X232]; 


# Define beams 
# Level 2
element	elasticBeamColumn	2121221	121	221	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2221321	221	321	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2321421	321	421	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	truss	242152	421	52	$AreaRigid	$TrussMatID; 

# Level 3
element	elasticBeamColumn	2131231	131	231	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2231331	231	331	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2331431	331	431	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	truss	243153	431	53	$AreaRigid	$TrussMatID; 

# Level 4
element	elasticBeamColumn	2141241	141	241	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2241341	241	341	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2341441	341	441	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	truss	244154	441	54	$AreaRigid	$TrussMatID; 

# Level 5
element	elasticBeamColumn	2151251	151	251	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2251351	251	351	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2351451	351	451	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	truss	245155	451	55	$AreaRigid	$TrussMatID; 

# Level 6
element	elasticBeamColumn	2161261	161	261	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2261361	261	361	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2361461	361	461	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	truss	246156	461	56	$AreaRigid	$TrussMatID; 

# Level 7
element	elasticBeamColumn	2171271	171	271	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2271371	271	371	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2371471	371	471	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	truss	247157	471	57	$AreaRigid	$TrussMatID; 

# Level 8
element	elasticBeamColumn	2181281	181	281	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2281381	281	381	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2381481	381	481	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	truss	248158	481	58	$AreaRigid	$TrussMatID; 

# Level 9
element	elasticBeamColumn	2191291	191	291	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2291391	291	391	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2391491	391	491	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	truss	249159	491	59	$AreaRigid	$TrussMatID; 

# Level 10
element	elasticBeamColumn	211012101	1101	2101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	221013101	2101	3101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	231014101	3101	4101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	truss	24101510	4101	510	$AreaRigid	$TrussMatID; 

# Level 11
element	elasticBeamColumn	211112111	1111	2111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	221113111	2111	3111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	231114111	3111	4111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	truss	24111511	4111	511	$AreaRigid	$TrussMatID; 

# Level 12
element	elasticBeamColumn	211212121	1121	2121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	221213121	2121	3121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	231214121	3121	4121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	truss	24121512	4121	512	$AreaRigid	$TrussMatID; 

# Level 13
element	elasticBeamColumn	211312131	1131	2131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	221313131	2131	3131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	231314131	3131	4131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	truss	24131513	4131	513	$AreaRigid	$TrussMatID; 

# Level 14
element	elasticBeamColumn	211412141	1141	2141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	221413141	2141	3141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	231414141	3141	4141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	truss	24141514	4141	514	$AreaRigid	$TrussMatID; 

# Level 15
element	elasticBeamColumn	211512151	1151	2151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	221513151	2151	3151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	231514151	3151	4151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	truss	24151515	4151	515	$AreaRigid	$TrussMatID; 

# Level 16
element	elasticBeamColumn	211612161	1161	2161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	221613161	2161	3161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	231614161	3161	4161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	truss	24161516	4161	516	$AreaRigid	$TrussMatID; 

# Level 17
element	elasticBeamColumn	211712171	1171	2171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	221713171	2171	3171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	231714171	3171	4171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	truss	24171517	4171	517	$AreaRigid	$TrussMatID; 

# Level 18
element	elasticBeamColumn	211812181	1181	2181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	221813181	2181	3181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	231814181	3181	4181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	truss	24181518	4181	518	$AreaRigid	$TrussMatID; 

# Level 19
element	elasticBeamColumn	211912191	1191	2191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	221913191	2191	3191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	231914191	3191	4191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	truss	24191519	4191	519	$AreaRigid	$TrussMatID; 

# Level 20
element	elasticBeamColumn	212012201	1201	2201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	222013201	2201	3201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	232014201	3201	4201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	truss	24201520	4201	520	$AreaRigid	$TrussMatID; 

=======
# This file will be used to define beam elements 


# Define beam section sizes 
set	BeamLevel2	[SectionProperty W36X232]; 
set	BeamLevel3	[SectionProperty W36X232]; 
set	BeamLevel4	[SectionProperty W36X232]; 
set	BeamLevel5	[SectionProperty W36X232]; 
set	BeamLevel6	[SectionProperty W36X232]; 
set	BeamLevel7	[SectionProperty W36X232]; 
set	BeamLevel8	[SectionProperty W36X232]; 
set	BeamLevel9	[SectionProperty W36X232]; 
set	BeamLevel10	[SectionProperty W36X232]; 
set	BeamLevel11	[SectionProperty W36X232]; 
set	BeamLevel12	[SectionProperty W36X232]; 
set	BeamLevel13	[SectionProperty W36X232]; 
set	BeamLevel14	[SectionProperty W36X232]; 
set	BeamLevel15	[SectionProperty W36X232]; 
set	BeamLevel16	[SectionProperty W36X232]; 
set	BeamLevel17	[SectionProperty W36X232]; 
set	BeamLevel18	[SectionProperty W36X232]; 
set	BeamLevel19	[SectionProperty W36X232]; 
set	BeamLevel20	[SectionProperty W36X232]; 


# Define beams 
# Level 2
element	elasticBeamColumn	2121221	121	221	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2221321	221	321	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2321421	321	421	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	truss	242152	421	52	$AreaRigid	$TrussMatID; 

# Level 3
element	elasticBeamColumn	2131231	131	231	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2231331	231	331	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2331431	331	431	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	truss	243153	431	53	$AreaRigid	$TrussMatID; 

# Level 4
element	elasticBeamColumn	2141241	141	241	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2241341	241	341	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2341441	341	441	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	truss	244154	441	54	$AreaRigid	$TrussMatID; 

# Level 5
element	elasticBeamColumn	2151251	151	251	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2251351	251	351	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2351451	351	451	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	truss	245155	451	55	$AreaRigid	$TrussMatID; 

# Level 6
element	elasticBeamColumn	2161261	161	261	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2261361	261	361	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2361461	361	461	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	truss	246156	461	56	$AreaRigid	$TrussMatID; 

# Level 7
element	elasticBeamColumn	2171271	171	271	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2271371	271	371	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2371471	371	471	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	truss	247157	471	57	$AreaRigid	$TrussMatID; 

# Level 8
element	elasticBeamColumn	2181281	181	281	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2281381	281	381	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2381481	381	481	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	truss	248158	481	58	$AreaRigid	$TrussMatID; 

# Level 9
element	elasticBeamColumn	2191291	191	291	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2291391	291	391	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2391491	391	491	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	truss	249159	491	59	$AreaRigid	$TrussMatID; 

# Level 10
element	elasticBeamColumn	211012101	1101	2101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	221013101	2101	3101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	231014101	3101	4101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	truss	24101510	4101	510	$AreaRigid	$TrussMatID; 

# Level 11
element	elasticBeamColumn	211112111	1111	2111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	221113111	2111	3111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	231114111	3111	4111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	truss	24111511	4111	511	$AreaRigid	$TrussMatID; 

# Level 12
element	elasticBeamColumn	211212121	1121	2121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	221213121	2121	3121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	231214121	3121	4121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	truss	24121512	4121	512	$AreaRigid	$TrussMatID; 

# Level 13
element	elasticBeamColumn	211312131	1131	2131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	221313131	2131	3131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	231314131	3131	4131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	truss	24131513	4131	513	$AreaRigid	$TrussMatID; 

# Level 14
element	elasticBeamColumn	211412141	1141	2141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	221413141	2141	3141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	231414141	3141	4141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	truss	24141514	4141	514	$AreaRigid	$TrussMatID; 

# Level 15
element	elasticBeamColumn	211512151	1151	2151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	221513151	2151	3151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	231514151	3151	4151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	truss	24151515	4151	515	$AreaRigid	$TrussMatID; 

# Level 16
element	elasticBeamColumn	211612161	1161	2161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	221613161	2161	3161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	231614161	3161	4161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	truss	24161516	4161	516	$AreaRigid	$TrussMatID; 

# Level 17
element	elasticBeamColumn	211712171	1171	2171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	221713171	2171	3171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	231714171	3171	4171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	truss	24171517	4171	517	$AreaRigid	$TrussMatID; 

# Level 18
element	elasticBeamColumn	211812181	1181	2181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	221813181	2181	3181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	231814181	3181	4181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	truss	24181518	4181	518	$AreaRigid	$TrussMatID; 

# Level 19
element	elasticBeamColumn	211912191	1191	2191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	221913191	2191	3191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	231914191	3191	4191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	truss	24191519	4191	519	$AreaRigid	$TrussMatID; 

# Level 20
element	elasticBeamColumn	212012201	1201	2201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	222013201	2201	3201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	232014201	3201	4201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	truss	24201520	4201	520	$AreaRigid	$TrussMatID; 

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Beams defined"