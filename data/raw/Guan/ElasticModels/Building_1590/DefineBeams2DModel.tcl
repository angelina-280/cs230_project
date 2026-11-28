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
set	BeamLevel19	[SectionProperty W36X210]; 
set	BeamLevel20	[SectionProperty W21X132]; 


# Define beams 
# Level 2
element	elasticBeamColumn	2121221	121	221	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2221321	221	321	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2321421	321	421	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2421521	421	521	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2521621	521	621	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	truss	262172	621	72	$AreaRigid	$TrussMatID; 

# Level 3
element	elasticBeamColumn	2131231	131	231	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2231331	231	331	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2331431	331	431	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2431531	431	531	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2531631	531	631	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	truss	263173	631	73	$AreaRigid	$TrussMatID; 

# Level 4
element	elasticBeamColumn	2141241	141	241	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2241341	241	341	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2341441	341	441	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2441541	441	541	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2541641	541	641	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	truss	264174	641	74	$AreaRigid	$TrussMatID; 

# Level 5
element	elasticBeamColumn	2151251	151	251	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2251351	251	351	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2351451	351	451	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2451551	451	551	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2551651	551	651	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	truss	265175	651	75	$AreaRigid	$TrussMatID; 

# Level 6
element	elasticBeamColumn	2161261	161	261	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2261361	261	361	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2361461	361	461	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2461561	461	561	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2561661	561	661	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	truss	266176	661	76	$AreaRigid	$TrussMatID; 

# Level 7
element	elasticBeamColumn	2171271	171	271	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2271371	271	371	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2371471	371	471	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2471571	471	571	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2571671	571	671	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	truss	267177	671	77	$AreaRigid	$TrussMatID; 

# Level 8
element	elasticBeamColumn	2181281	181	281	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2281381	281	381	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2381481	381	481	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2481581	481	581	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2581681	581	681	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	truss	268178	681	78	$AreaRigid	$TrussMatID; 

# Level 9
element	elasticBeamColumn	2191291	191	291	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2291391	291	391	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2391491	391	491	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2491591	491	591	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2591691	591	691	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	truss	269179	691	79	$AreaRigid	$TrussMatID; 

# Level 10
element	elasticBeamColumn	211012101	1101	2101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	221013101	2101	3101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	231014101	3101	4101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	241015101	4101	5101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	251016101	5101	6101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	truss	26101710	6101	710	$AreaRigid	$TrussMatID; 

# Level 11
element	elasticBeamColumn	211112111	1111	2111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	221113111	2111	3111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	231114111	3111	4111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	241115111	4111	5111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	251116111	5111	6111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	truss	26111711	6111	711	$AreaRigid	$TrussMatID; 

# Level 12
element	elasticBeamColumn	211212121	1121	2121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	221213121	2121	3121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	231214121	3121	4121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	241215121	4121	5121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	251216121	5121	6121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	truss	26121712	6121	712	$AreaRigid	$TrussMatID; 

# Level 13
element	elasticBeamColumn	211312131	1131	2131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	221313131	2131	3131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	231314131	3131	4131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	241315131	4131	5131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	251316131	5131	6131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	truss	26131713	6131	713	$AreaRigid	$TrussMatID; 

# Level 14
element	elasticBeamColumn	211412141	1141	2141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	221413141	2141	3141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	231414141	3141	4141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	241415141	4141	5141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	251416141	5141	6141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	truss	26141714	6141	714	$AreaRigid	$TrussMatID; 

# Level 15
element	elasticBeamColumn	211512151	1151	2151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	221513151	2151	3151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	231514151	3151	4151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	241515151	4151	5151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	251516151	5151	6151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	truss	26151715	6151	715	$AreaRigid	$TrussMatID; 

# Level 16
element	elasticBeamColumn	211612161	1161	2161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	221613161	2161	3161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	231614161	3161	4161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	241615161	4161	5161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	251616161	5161	6161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	truss	26161716	6161	716	$AreaRigid	$TrussMatID; 

# Level 17
element	elasticBeamColumn	211712171	1171	2171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	221713171	2171	3171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	231714171	3171	4171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	241715171	4171	5171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	251716171	5171	6171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	truss	26171717	6171	717	$AreaRigid	$TrussMatID; 

# Level 18
element	elasticBeamColumn	211812181	1181	2181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	221813181	2181	3181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	231814181	3181	4181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	241815181	4181	5181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	251816181	5181	6181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	truss	26181718	6181	718	$AreaRigid	$TrussMatID; 

# Level 19
element	elasticBeamColumn	211912191	1191	2191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	221913191	2191	3191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	231914191	3191	4191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	241915191	4191	5191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	251916191	5191	6191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	truss	26191719	6191	719	$AreaRigid	$TrussMatID; 

# Level 20
element	elasticBeamColumn	212012201	1201	2201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	222013201	2201	3201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	232014201	3201	4201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	242015201	4201	5201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	252016201	5201	6201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	truss	26201720	6201	720	$AreaRigid	$TrussMatID; 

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
set	BeamLevel19	[SectionProperty W36X210]; 
set	BeamLevel20	[SectionProperty W21X132]; 


# Define beams 
# Level 2
element	elasticBeamColumn	2121221	121	221	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2221321	221	321	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2321421	321	421	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2421521	421	521	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	elasticBeamColumn	2521621	521	621	[lindex $BeamLevel2 2]	$Es	[lindex $BeamLevel2 6]	$LinearTransf; 
element	truss	262172	621	72	$AreaRigid	$TrussMatID; 

# Level 3
element	elasticBeamColumn	2131231	131	231	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2231331	231	331	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2331431	331	431	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2431531	431	531	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	elasticBeamColumn	2531631	531	631	[lindex $BeamLevel3 2]	$Es	[lindex $BeamLevel3 6]	$LinearTransf; 
element	truss	263173	631	73	$AreaRigid	$TrussMatID; 

# Level 4
element	elasticBeamColumn	2141241	141	241	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2241341	241	341	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2341441	341	441	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2441541	441	541	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	elasticBeamColumn	2541641	541	641	[lindex $BeamLevel4 2]	$Es	[lindex $BeamLevel4 6]	$LinearTransf; 
element	truss	264174	641	74	$AreaRigid	$TrussMatID; 

# Level 5
element	elasticBeamColumn	2151251	151	251	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2251351	251	351	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2351451	351	451	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2451551	451	551	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	elasticBeamColumn	2551651	551	651	[lindex $BeamLevel5 2]	$Es	[lindex $BeamLevel5 6]	$LinearTransf; 
element	truss	265175	651	75	$AreaRigid	$TrussMatID; 

# Level 6
element	elasticBeamColumn	2161261	161	261	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2261361	261	361	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2361461	361	461	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2461561	461	561	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	elasticBeamColumn	2561661	561	661	[lindex $BeamLevel6 2]	$Es	[lindex $BeamLevel6 6]	$LinearTransf; 
element	truss	266176	661	76	$AreaRigid	$TrussMatID; 

# Level 7
element	elasticBeamColumn	2171271	171	271	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2271371	271	371	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2371471	371	471	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2471571	471	571	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	elasticBeamColumn	2571671	571	671	[lindex $BeamLevel7 2]	$Es	[lindex $BeamLevel7 6]	$LinearTransf; 
element	truss	267177	671	77	$AreaRigid	$TrussMatID; 

# Level 8
element	elasticBeamColumn	2181281	181	281	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2281381	281	381	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2381481	381	481	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2481581	481	581	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	elasticBeamColumn	2581681	581	681	[lindex $BeamLevel8 2]	$Es	[lindex $BeamLevel8 6]	$LinearTransf; 
element	truss	268178	681	78	$AreaRigid	$TrussMatID; 

# Level 9
element	elasticBeamColumn	2191291	191	291	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2291391	291	391	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2391491	391	491	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2491591	491	591	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	elasticBeamColumn	2591691	591	691	[lindex $BeamLevel9 2]	$Es	[lindex $BeamLevel9 6]	$LinearTransf; 
element	truss	269179	691	79	$AreaRigid	$TrussMatID; 

# Level 10
element	elasticBeamColumn	211012101	1101	2101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	221013101	2101	3101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	231014101	3101	4101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	241015101	4101	5101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	elasticBeamColumn	251016101	5101	6101	[lindex $BeamLevel10 2]	$Es	[lindex $BeamLevel10 6]	$LinearTransf; 
element	truss	26101710	6101	710	$AreaRigid	$TrussMatID; 

# Level 11
element	elasticBeamColumn	211112111	1111	2111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	221113111	2111	3111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	231114111	3111	4111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	241115111	4111	5111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	elasticBeamColumn	251116111	5111	6111	[lindex $BeamLevel11 2]	$Es	[lindex $BeamLevel11 6]	$LinearTransf; 
element	truss	26111711	6111	711	$AreaRigid	$TrussMatID; 

# Level 12
element	elasticBeamColumn	211212121	1121	2121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	221213121	2121	3121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	231214121	3121	4121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	241215121	4121	5121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	elasticBeamColumn	251216121	5121	6121	[lindex $BeamLevel12 2]	$Es	[lindex $BeamLevel12 6]	$LinearTransf; 
element	truss	26121712	6121	712	$AreaRigid	$TrussMatID; 

# Level 13
element	elasticBeamColumn	211312131	1131	2131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	221313131	2131	3131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	231314131	3131	4131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	241315131	4131	5131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	elasticBeamColumn	251316131	5131	6131	[lindex $BeamLevel13 2]	$Es	[lindex $BeamLevel13 6]	$LinearTransf; 
element	truss	26131713	6131	713	$AreaRigid	$TrussMatID; 

# Level 14
element	elasticBeamColumn	211412141	1141	2141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	221413141	2141	3141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	231414141	3141	4141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	241415141	4141	5141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	elasticBeamColumn	251416141	5141	6141	[lindex $BeamLevel14 2]	$Es	[lindex $BeamLevel14 6]	$LinearTransf; 
element	truss	26141714	6141	714	$AreaRigid	$TrussMatID; 

# Level 15
element	elasticBeamColumn	211512151	1151	2151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	221513151	2151	3151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	231514151	3151	4151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	241515151	4151	5151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	elasticBeamColumn	251516151	5151	6151	[lindex $BeamLevel15 2]	$Es	[lindex $BeamLevel15 6]	$LinearTransf; 
element	truss	26151715	6151	715	$AreaRigid	$TrussMatID; 

# Level 16
element	elasticBeamColumn	211612161	1161	2161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	221613161	2161	3161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	231614161	3161	4161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	241615161	4161	5161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	elasticBeamColumn	251616161	5161	6161	[lindex $BeamLevel16 2]	$Es	[lindex $BeamLevel16 6]	$LinearTransf; 
element	truss	26161716	6161	716	$AreaRigid	$TrussMatID; 

# Level 17
element	elasticBeamColumn	211712171	1171	2171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	221713171	2171	3171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	231714171	3171	4171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	241715171	4171	5171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	elasticBeamColumn	251716171	5171	6171	[lindex $BeamLevel17 2]	$Es	[lindex $BeamLevel17 6]	$LinearTransf; 
element	truss	26171717	6171	717	$AreaRigid	$TrussMatID; 

# Level 18
element	elasticBeamColumn	211812181	1181	2181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	221813181	2181	3181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	231814181	3181	4181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	241815181	4181	5181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	elasticBeamColumn	251816181	5181	6181	[lindex $BeamLevel18 2]	$Es	[lindex $BeamLevel18 6]	$LinearTransf; 
element	truss	26181718	6181	718	$AreaRigid	$TrussMatID; 

# Level 19
element	elasticBeamColumn	211912191	1191	2191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	221913191	2191	3191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	231914191	3191	4191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	241915191	4191	5191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	elasticBeamColumn	251916191	5191	6191	[lindex $BeamLevel19 2]	$Es	[lindex $BeamLevel19 6]	$LinearTransf; 
element	truss	26191719	6191	719	$AreaRigid	$TrussMatID; 

# Level 20
element	elasticBeamColumn	212012201	1201	2201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	222013201	2201	3201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	232014201	3201	4201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	242015201	4201	5201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	elasticBeamColumn	252016201	5201	6201	[lindex $BeamLevel20 2]	$Es	[lindex $BeamLevel20 6]	$LinearTransf; 
element	truss	26201720	6201	720	$AreaRigid	$TrussMatID; 

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Beams defined"