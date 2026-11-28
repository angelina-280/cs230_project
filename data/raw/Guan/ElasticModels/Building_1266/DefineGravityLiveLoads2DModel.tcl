<<<<<<< HEAD
# Define gravity live loads


# Assign uniform beam dead load values (kip/inch)
set	BeamDeadLoadFloor2	0.137500; 
set	BeamDeadLoadFloor3	0.137500; 
set	BeamDeadLoadFloor4	0.137500; 
set	BeamDeadLoadFloor5	0.137500; 
set	BeamDeadLoadFloor6	0.137500; 
set	BeamDeadLoadFloor7	0.137500; 
set	BeamDeadLoadFloor8	0.137500; 
set	BeamDeadLoadFloor9	0.137500; 
set	BeamDeadLoadFloor10	0.137500; 
set	BeamDeadLoadFloor11	0.137500; 
set	BeamDeadLoadFloor12	0.137500; 
set	BeamDeadLoadFloor13	0.137500; 
set	BeamDeadLoadFloor14	0.137500; 
set	BeamDeadLoadFloor15	0.143750; 

# Assign uniform beam live load values (kip/inch)
set	BeamLiveLoadFloor2	0.062500; 
set	BeamLiveLoadFloor3	0.062500; 
set	BeamLiveLoadFloor4	0.062500; 
set	BeamLiveLoadFloor5	0.062500; 
set	BeamLiveLoadFloor6	0.062500; 
set	BeamLiveLoadFloor7	0.062500; 
set	BeamLiveLoadFloor8	0.062500; 
set	BeamLiveLoadFloor9	0.062500; 
set	BeamLiveLoadFloor10	0.062500; 
set	BeamLiveLoadFloor11	0.062500; 
set	BeamLiveLoadFloor12	0.062500; 
set	BeamLiveLoadFloor13	0.062500; 
set	BeamLiveLoadFloor14	0.062500; 
set	BeamLiveLoadFloor15	0.025000; 

# Assign point dead load values on leaning column: kip
set	LeaningColumnDeadLoadFloor2	1237.500000; 
set	LeaningColumnDeadLoadFloor3	1237.500000; 
set	LeaningColumnDeadLoadFloor4	1237.500000; 
set	LeaningColumnDeadLoadFloor5	1237.500000; 
set	LeaningColumnDeadLoadFloor6	1237.500000; 
set	LeaningColumnDeadLoadFloor7	1237.500000; 
set	LeaningColumnDeadLoadFloor8	1237.500000; 
set	LeaningColumnDeadLoadFloor9	1237.500000; 
set	LeaningColumnDeadLoadFloor10	1237.500000; 
set	LeaningColumnDeadLoadFloor11	1237.500000; 
set	LeaningColumnDeadLoadFloor12	1237.500000; 
set	LeaningColumnDeadLoadFloor13	1237.500000; 
set	LeaningColumnDeadLoadFloor14	1237.500000; 
set	LeaningColumnDeadLoadFloor15	1293.750000; 

# Assign point live load values on leaning column (kip)
set	LeaningColumnLiveLoadFloor2	562.500000; 
set	LeaningColumnLiveLoadFloor3	562.500000; 
set	LeaningColumnLiveLoadFloor4	562.500000; 
set	LeaningColumnLiveLoadFloor5	562.500000; 
set	LeaningColumnLiveLoadFloor6	562.500000; 
set	LeaningColumnLiveLoadFloor7	562.500000; 
set	LeaningColumnLiveLoadFloor8	562.500000; 
set	LeaningColumnLiveLoadFloor9	562.500000; 
set	LeaningColumnLiveLoadFloor10	562.500000; 
set	LeaningColumnLiveLoadFloor11	562.500000; 
set	LeaningColumnLiveLoadFloor12	562.500000; 
set	LeaningColumnLiveLoadFloor13	562.500000; 
set	LeaningColumnLiveLoadFloor14	562.500000; 
set	LeaningColumnLiveLoadFloor15	562.500000; 

# Assign lateral load values caused by earthquake (kip)
set	LateralLoad	[list	1.120375	4.481501	10.083378	17.926006	28.009384	40.333512	54.898392	71.704022	90.750403	112.037534	135.565417	161.334050	189.343433	229.575093];


# Define uniform loads on beams
# Load combinations:
# 101 Dead load only
# 102 Live load only
# 103 Earthquake load only
# 104 Gravity and earthquake (for calculation of drift)
pattern	Plain	102	Constant	{# Level2
eleLoad	-ele	2121221	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2221321	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2321421	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2421521	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2521621	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 

# Level3
eleLoad	-ele	2131231	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2231331	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2331431	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2431531	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2531631	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 

# Level4
eleLoad	-ele	2141241	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2241341	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2341441	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2441541	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2541641	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 

# Level5
eleLoad	-ele	2151251	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2251351	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2351451	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2451551	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2551651	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 

# Level6
eleLoad	-ele	2161261	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2261361	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2361461	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2461561	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2561661	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 

# Level7
eleLoad	-ele	2171271	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2271371	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2371471	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2471571	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2571671	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 

# Level8
eleLoad	-ele	2181281	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2281381	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2381481	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2481581	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2581681	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 

# Level9
eleLoad	-ele	2191291	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2291391	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2391491	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2491591	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2591691	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 

# Level10
eleLoad	-ele	211012101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 
eleLoad	-ele	221013101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 
eleLoad	-ele	231014101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 
eleLoad	-ele	241015101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 
eleLoad	-ele	251016101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 

# Level11
eleLoad	-ele	211112111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 
eleLoad	-ele	221113111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 
eleLoad	-ele	231114111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 
eleLoad	-ele	241115111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 
eleLoad	-ele	251116111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 

# Level12
eleLoad	-ele	211212121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 
eleLoad	-ele	221213121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 
eleLoad	-ele	231214121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 
eleLoad	-ele	241215121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 
eleLoad	-ele	251216121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 

# Level13
eleLoad	-ele	211312131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 
eleLoad	-ele	221313131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 
eleLoad	-ele	231314131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 
eleLoad	-ele	241315131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 
eleLoad	-ele	251316131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 

# Level14
eleLoad	-ele	211412141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 
eleLoad	-ele	221413141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 
eleLoad	-ele	231414141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 
eleLoad	-ele	241415141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 
eleLoad	-ele	251416141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 

# Level15
eleLoad	-ele	211512151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 
eleLoad	-ele	221513151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 
eleLoad	-ele	231514151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 
eleLoad	-ele	241515151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 
eleLoad	-ele	251516151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 



# Define point loads on leaning column
load	72	0	[expr -1*$LeaningColumnLiveLoadFloor2]	0; 
load	73	0	[expr -1*$LeaningColumnLiveLoadFloor3]	0; 
load	74	0	[expr -1*$LeaningColumnLiveLoadFloor4]	0; 
load	75	0	[expr -1*$LeaningColumnLiveLoadFloor5]	0; 
load	76	0	[expr -1*$LeaningColumnLiveLoadFloor6]	0; 
load	77	0	[expr -1*$LeaningColumnLiveLoadFloor7]	0; 
load	78	0	[expr -1*$LeaningColumnLiveLoadFloor8]	0; 
load	79	0	[expr -1*$LeaningColumnLiveLoadFloor9]	0; 
load	710	0	[expr -1*$LeaningColumnLiveLoadFloor10]	0; 
load	711	0	[expr -1*$LeaningColumnLiveLoadFloor11]	0; 
load	712	0	[expr -1*$LeaningColumnLiveLoadFloor12]	0; 
load	713	0	[expr -1*$LeaningColumnLiveLoadFloor13]	0; 
load	714	0	[expr -1*$LeaningColumnLiveLoadFloor14]	0; 
load	715	0	[expr -1*$LeaningColumnLiveLoadFloor15]	0; 

}
=======
# Define gravity live loads


# Assign uniform beam dead load values (kip/inch)
set	BeamDeadLoadFloor2	0.137500; 
set	BeamDeadLoadFloor3	0.137500; 
set	BeamDeadLoadFloor4	0.137500; 
set	BeamDeadLoadFloor5	0.137500; 
set	BeamDeadLoadFloor6	0.137500; 
set	BeamDeadLoadFloor7	0.137500; 
set	BeamDeadLoadFloor8	0.137500; 
set	BeamDeadLoadFloor9	0.137500; 
set	BeamDeadLoadFloor10	0.137500; 
set	BeamDeadLoadFloor11	0.137500; 
set	BeamDeadLoadFloor12	0.137500; 
set	BeamDeadLoadFloor13	0.137500; 
set	BeamDeadLoadFloor14	0.137500; 
set	BeamDeadLoadFloor15	0.143750; 

# Assign uniform beam live load values (kip/inch)
set	BeamLiveLoadFloor2	0.062500; 
set	BeamLiveLoadFloor3	0.062500; 
set	BeamLiveLoadFloor4	0.062500; 
set	BeamLiveLoadFloor5	0.062500; 
set	BeamLiveLoadFloor6	0.062500; 
set	BeamLiveLoadFloor7	0.062500; 
set	BeamLiveLoadFloor8	0.062500; 
set	BeamLiveLoadFloor9	0.062500; 
set	BeamLiveLoadFloor10	0.062500; 
set	BeamLiveLoadFloor11	0.062500; 
set	BeamLiveLoadFloor12	0.062500; 
set	BeamLiveLoadFloor13	0.062500; 
set	BeamLiveLoadFloor14	0.062500; 
set	BeamLiveLoadFloor15	0.025000; 

# Assign point dead load values on leaning column: kip
set	LeaningColumnDeadLoadFloor2	1237.500000; 
set	LeaningColumnDeadLoadFloor3	1237.500000; 
set	LeaningColumnDeadLoadFloor4	1237.500000; 
set	LeaningColumnDeadLoadFloor5	1237.500000; 
set	LeaningColumnDeadLoadFloor6	1237.500000; 
set	LeaningColumnDeadLoadFloor7	1237.500000; 
set	LeaningColumnDeadLoadFloor8	1237.500000; 
set	LeaningColumnDeadLoadFloor9	1237.500000; 
set	LeaningColumnDeadLoadFloor10	1237.500000; 
set	LeaningColumnDeadLoadFloor11	1237.500000; 
set	LeaningColumnDeadLoadFloor12	1237.500000; 
set	LeaningColumnDeadLoadFloor13	1237.500000; 
set	LeaningColumnDeadLoadFloor14	1237.500000; 
set	LeaningColumnDeadLoadFloor15	1293.750000; 

# Assign point live load values on leaning column (kip)
set	LeaningColumnLiveLoadFloor2	562.500000; 
set	LeaningColumnLiveLoadFloor3	562.500000; 
set	LeaningColumnLiveLoadFloor4	562.500000; 
set	LeaningColumnLiveLoadFloor5	562.500000; 
set	LeaningColumnLiveLoadFloor6	562.500000; 
set	LeaningColumnLiveLoadFloor7	562.500000; 
set	LeaningColumnLiveLoadFloor8	562.500000; 
set	LeaningColumnLiveLoadFloor9	562.500000; 
set	LeaningColumnLiveLoadFloor10	562.500000; 
set	LeaningColumnLiveLoadFloor11	562.500000; 
set	LeaningColumnLiveLoadFloor12	562.500000; 
set	LeaningColumnLiveLoadFloor13	562.500000; 
set	LeaningColumnLiveLoadFloor14	562.500000; 
set	LeaningColumnLiveLoadFloor15	562.500000; 

# Assign lateral load values caused by earthquake (kip)
set	LateralLoad	[list	1.120375	4.481501	10.083378	17.926006	28.009384	40.333512	54.898392	71.704022	90.750403	112.037534	135.565417	161.334050	189.343433	229.575093];


# Define uniform loads on beams
# Load combinations:
# 101 Dead load only
# 102 Live load only
# 103 Earthquake load only
# 104 Gravity and earthquake (for calculation of drift)
pattern	Plain	102	Constant	{# Level2
eleLoad	-ele	2121221	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2221321	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2321421	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2421521	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2521621	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor2]; 

# Level3
eleLoad	-ele	2131231	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2231331	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2331431	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2431531	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2531631	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor3]; 

# Level4
eleLoad	-ele	2141241	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2241341	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2341441	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2441541	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2541641	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor4]; 

# Level5
eleLoad	-ele	2151251	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2251351	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2351451	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2451551	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2551651	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor5]; 

# Level6
eleLoad	-ele	2161261	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2261361	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2361461	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2461561	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2561661	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor6]; 

# Level7
eleLoad	-ele	2171271	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2271371	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2371471	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2471571	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2571671	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor7]; 

# Level8
eleLoad	-ele	2181281	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2281381	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2381481	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2481581	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2581681	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor8]; 

# Level9
eleLoad	-ele	2191291	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2291391	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2391491	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2491591	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2591691	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor9]; 

# Level10
eleLoad	-ele	211012101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 
eleLoad	-ele	221013101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 
eleLoad	-ele	231014101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 
eleLoad	-ele	241015101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 
eleLoad	-ele	251016101	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor10]; 

# Level11
eleLoad	-ele	211112111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 
eleLoad	-ele	221113111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 
eleLoad	-ele	231114111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 
eleLoad	-ele	241115111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 
eleLoad	-ele	251116111	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor11]; 

# Level12
eleLoad	-ele	211212121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 
eleLoad	-ele	221213121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 
eleLoad	-ele	231214121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 
eleLoad	-ele	241215121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 
eleLoad	-ele	251216121	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor12]; 

# Level13
eleLoad	-ele	211312131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 
eleLoad	-ele	221313131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 
eleLoad	-ele	231314131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 
eleLoad	-ele	241315131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 
eleLoad	-ele	251316131	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor13]; 

# Level14
eleLoad	-ele	211412141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 
eleLoad	-ele	221413141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 
eleLoad	-ele	231414141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 
eleLoad	-ele	241415141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 
eleLoad	-ele	251416141	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor14]; 

# Level15
eleLoad	-ele	211512151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 
eleLoad	-ele	221513151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 
eleLoad	-ele	231514151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 
eleLoad	-ele	241515151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 
eleLoad	-ele	251516151	-type	-beamUniform	[expr -1*$BeamLiveLoadFloor15]; 



# Define point loads on leaning column
load	72	0	[expr -1*$LeaningColumnLiveLoadFloor2]	0; 
load	73	0	[expr -1*$LeaningColumnLiveLoadFloor3]	0; 
load	74	0	[expr -1*$LeaningColumnLiveLoadFloor4]	0; 
load	75	0	[expr -1*$LeaningColumnLiveLoadFloor5]	0; 
load	76	0	[expr -1*$LeaningColumnLiveLoadFloor6]	0; 
load	77	0	[expr -1*$LeaningColumnLiveLoadFloor7]	0; 
load	78	0	[expr -1*$LeaningColumnLiveLoadFloor8]	0; 
load	79	0	[expr -1*$LeaningColumnLiveLoadFloor9]	0; 
load	710	0	[expr -1*$LeaningColumnLiveLoadFloor10]	0; 
load	711	0	[expr -1*$LeaningColumnLiveLoadFloor11]	0; 
load	712	0	[expr -1*$LeaningColumnLiveLoadFloor12]	0; 
load	713	0	[expr -1*$LeaningColumnLiveLoadFloor13]	0; 
load	714	0	[expr -1*$LeaningColumnLiveLoadFloor14]	0; 
load	715	0	[expr -1*$LeaningColumnLiveLoadFloor15]	0; 

}
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Live load defined"