<<<<<<< HEAD
# Define gravity live loads


# Assign uniform beam dead load values (kip/inch)
set	BeamDeadLoadFloor2	0.091667; 
set	BeamDeadLoadFloor3	0.091667; 
set	BeamDeadLoadFloor4	0.091667; 
set	BeamDeadLoadFloor5	0.091667; 
set	BeamDeadLoadFloor6	0.091667; 
set	BeamDeadLoadFloor7	0.091667; 
set	BeamDeadLoadFloor8	0.091667; 
set	BeamDeadLoadFloor9	0.091667; 
set	BeamDeadLoadFloor10	0.091667; 
set	BeamDeadLoadFloor11	0.091667; 
set	BeamDeadLoadFloor12	0.091667; 
set	BeamDeadLoadFloor13	0.091667; 
set	BeamDeadLoadFloor14	0.091667; 
set	BeamDeadLoadFloor15	0.091667; 
set	BeamDeadLoadFloor16	0.091667; 
set	BeamDeadLoadFloor17	0.091667; 
set	BeamDeadLoadFloor18	0.091667; 
set	BeamDeadLoadFloor19	0.091667; 
set	BeamDeadLoadFloor20	0.095833; 

# Assign uniform beam live load values (kip/inch)
set	BeamLiveLoadFloor2	0.041667; 
set	BeamLiveLoadFloor3	0.041667; 
set	BeamLiveLoadFloor4	0.041667; 
set	BeamLiveLoadFloor5	0.041667; 
set	BeamLiveLoadFloor6	0.041667; 
set	BeamLiveLoadFloor7	0.041667; 
set	BeamLiveLoadFloor8	0.041667; 
set	BeamLiveLoadFloor9	0.041667; 
set	BeamLiveLoadFloor10	0.041667; 
set	BeamLiveLoadFloor11	0.041667; 
set	BeamLiveLoadFloor12	0.041667; 
set	BeamLiveLoadFloor13	0.041667; 
set	BeamLiveLoadFloor14	0.041667; 
set	BeamLiveLoadFloor15	0.041667; 
set	BeamLiveLoadFloor16	0.041667; 
set	BeamLiveLoadFloor17	0.041667; 
set	BeamLiveLoadFloor18	0.041667; 
set	BeamLiveLoadFloor19	0.041667; 
set	BeamLiveLoadFloor20	0.016667; 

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
set	LeaningColumnDeadLoadFloor15	1237.500000; 
set	LeaningColumnDeadLoadFloor16	1237.500000; 
set	LeaningColumnDeadLoadFloor17	1237.500000; 
set	LeaningColumnDeadLoadFloor18	1237.500000; 
set	LeaningColumnDeadLoadFloor19	1237.500000; 
set	LeaningColumnDeadLoadFloor20	1293.750000; 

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
set	LeaningColumnLiveLoadFloor16	562.500000; 
set	LeaningColumnLiveLoadFloor17	562.500000; 
set	LeaningColumnLiveLoadFloor18	562.500000; 
set	LeaningColumnLiveLoadFloor19	562.500000; 
set	LeaningColumnLiveLoadFloor20	562.500000; 

# Assign lateral load values caused by earthquake (kip)
set	LateralLoad	[list	0.625616	2.502464	5.630545	10.009857	15.640402	22.522179	30.655188	40.039429	50.674902	62.561608	75.699545	90.088715	105.729117	122.620751	140.763617	160.157716	180.803046	202.699609	236.113195];


# Load combinations:
# 101 Dead load only
# 102 Live load only
# 103 Earthquake load only
# 104 Gravity and earthquake (for calculation of drift)
pattern	Plain	104	Constant	{# Define uniform loads on beams

# Level2
eleLoad	-ele	2121221	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2221321	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2321421	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2421521	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2521621	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 

# Level3
eleLoad	-ele	2131231	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2231331	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2331431	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2431531	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2531631	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 

# Level4
eleLoad	-ele	2141241	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2241341	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2341441	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2441541	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2541641	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 

# Level5
eleLoad	-ele	2151251	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2251351	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2351451	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2451551	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2551651	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 

# Level6
eleLoad	-ele	2161261	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2261361	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2361461	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2461561	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2561661	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 

# Level7
eleLoad	-ele	2171271	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2271371	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2371471	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2471571	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2571671	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 

# Level8
eleLoad	-ele	2181281	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2281381	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2381481	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2481581	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2581681	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 

# Level9
eleLoad	-ele	2191291	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2291391	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2391491	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2491591	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2591691	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 

# Level10
eleLoad	-ele	211012101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 
eleLoad	-ele	221013101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 
eleLoad	-ele	231014101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 
eleLoad	-ele	241015101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 
eleLoad	-ele	251016101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 

# Level11
eleLoad	-ele	211112111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 
eleLoad	-ele	221113111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 
eleLoad	-ele	231114111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 
eleLoad	-ele	241115111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 
eleLoad	-ele	251116111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 

# Level12
eleLoad	-ele	211212121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 
eleLoad	-ele	221213121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 
eleLoad	-ele	231214121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 
eleLoad	-ele	241215121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 
eleLoad	-ele	251216121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 

# Level13
eleLoad	-ele	211312131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 
eleLoad	-ele	221313131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 
eleLoad	-ele	231314131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 
eleLoad	-ele	241315131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 
eleLoad	-ele	251316131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 

# Level14
eleLoad	-ele	211412141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 
eleLoad	-ele	221413141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 
eleLoad	-ele	231414141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 
eleLoad	-ele	241415141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 
eleLoad	-ele	251416141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 

# Level15
eleLoad	-ele	211512151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 
eleLoad	-ele	221513151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 
eleLoad	-ele	231514151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 
eleLoad	-ele	241515151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 
eleLoad	-ele	251516151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 

# Level16
eleLoad	-ele	211612161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 
eleLoad	-ele	221613161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 
eleLoad	-ele	231614161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 
eleLoad	-ele	241615161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 
eleLoad	-ele	251616161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 

# Level17
eleLoad	-ele	211712171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 
eleLoad	-ele	221713171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 
eleLoad	-ele	231714171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 
eleLoad	-ele	241715171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 
eleLoad	-ele	251716171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 

# Level18
eleLoad	-ele	211812181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 
eleLoad	-ele	221813181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 
eleLoad	-ele	231814181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 
eleLoad	-ele	241815181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 
eleLoad	-ele	251816181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 

# Level19
eleLoad	-ele	211912191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 
eleLoad	-ele	221913191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 
eleLoad	-ele	231914191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 
eleLoad	-ele	241915191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 
eleLoad	-ele	251916191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 

# Level20
eleLoad	-ele	212012201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 
eleLoad	-ele	222013201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 
eleLoad	-ele	232014201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 
eleLoad	-ele	242015201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 
eleLoad	-ele	252016201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 


# Define point loads on leaning column
load	72	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor2 -0.5*$LeaningColumnLiveLoadFloor2]	0;
load	73	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor3 -0.5*$LeaningColumnLiveLoadFloor3]	0;
load	74	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor4 -0.5*$LeaningColumnLiveLoadFloor4]	0;
load	75	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor5 -0.5*$LeaningColumnLiveLoadFloor5]	0;
load	76	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor6 -0.5*$LeaningColumnLiveLoadFloor6]	0;
load	77	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor7 -0.5*$LeaningColumnLiveLoadFloor7]	0;
load	78	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor8 -0.5*$LeaningColumnLiveLoadFloor8]	0;
load	79	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor9 -0.5*$LeaningColumnLiveLoadFloor9]	0;
load	710	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor10 -0.5*$LeaningColumnLiveLoadFloor10]	0;
load	711	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor11 -0.5*$LeaningColumnLiveLoadFloor11]	0;
load	712	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor12 -0.5*$LeaningColumnLiveLoadFloor12]	0;
load	713	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor13 -0.5*$LeaningColumnLiveLoadFloor13]	0;
load	714	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor14 -0.5*$LeaningColumnLiveLoadFloor14]	0;
load	715	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor15 -0.5*$LeaningColumnLiveLoadFloor15]	0;
load	716	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor16 -0.5*$LeaningColumnLiveLoadFloor16]	0;
load	717	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor17 -0.5*$LeaningColumnLiveLoadFloor17]	0;
load	718	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor18 -0.5*$LeaningColumnLiveLoadFloor18]	0;
load	719	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor19 -0.5*$LeaningColumnLiveLoadFloor19]	0;
load	720	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor20 -0.5*$LeaningColumnLiveLoadFloor20]	0;

# Define earthquake lateral loads
load	121	[lindex $LateralLoad 0]	0.0	0.0;	# Level2
load	131	[lindex $LateralLoad 1]	0.0	0.0;	# Level3
load	141	[lindex $LateralLoad 2]	0.0	0.0;	# Level4
load	151	[lindex $LateralLoad 3]	0.0	0.0;	# Level5
load	161	[lindex $LateralLoad 4]	0.0	0.0;	# Level6
load	171	[lindex $LateralLoad 5]	0.0	0.0;	# Level7
load	181	[lindex $LateralLoad 6]	0.0	0.0;	# Level8
load	191	[lindex $LateralLoad 7]	0.0	0.0;	# Level9
load	1101	[lindex $LateralLoad 8]	0.0	0.0;	# Level10
load	1111	[lindex $LateralLoad 9]	0.0	0.0;	# Level11
load	1121	[lindex $LateralLoad 10]	0.0	0.0;	# Level12
load	1131	[lindex $LateralLoad 11]	0.0	0.0;	# Level13
load	1141	[lindex $LateralLoad 12]	0.0	0.0;	# Level14
load	1151	[lindex $LateralLoad 13]	0.0	0.0;	# Level15
load	1161	[lindex $LateralLoad 14]	0.0	0.0;	# Level16
load	1171	[lindex $LateralLoad 15]	0.0	0.0;	# Level17
load	1181	[lindex $LateralLoad 16]	0.0	0.0;	# Level18
load	1191	[lindex $LateralLoad 17]	0.0	0.0;	# Level19
load	1201	[lindex $LateralLoad 18]	0.0	0.0;	# Level20


}
=======
# Define gravity live loads


# Assign uniform beam dead load values (kip/inch)
set	BeamDeadLoadFloor2	0.091667; 
set	BeamDeadLoadFloor3	0.091667; 
set	BeamDeadLoadFloor4	0.091667; 
set	BeamDeadLoadFloor5	0.091667; 
set	BeamDeadLoadFloor6	0.091667; 
set	BeamDeadLoadFloor7	0.091667; 
set	BeamDeadLoadFloor8	0.091667; 
set	BeamDeadLoadFloor9	0.091667; 
set	BeamDeadLoadFloor10	0.091667; 
set	BeamDeadLoadFloor11	0.091667; 
set	BeamDeadLoadFloor12	0.091667; 
set	BeamDeadLoadFloor13	0.091667; 
set	BeamDeadLoadFloor14	0.091667; 
set	BeamDeadLoadFloor15	0.091667; 
set	BeamDeadLoadFloor16	0.091667; 
set	BeamDeadLoadFloor17	0.091667; 
set	BeamDeadLoadFloor18	0.091667; 
set	BeamDeadLoadFloor19	0.091667; 
set	BeamDeadLoadFloor20	0.095833; 

# Assign uniform beam live load values (kip/inch)
set	BeamLiveLoadFloor2	0.041667; 
set	BeamLiveLoadFloor3	0.041667; 
set	BeamLiveLoadFloor4	0.041667; 
set	BeamLiveLoadFloor5	0.041667; 
set	BeamLiveLoadFloor6	0.041667; 
set	BeamLiveLoadFloor7	0.041667; 
set	BeamLiveLoadFloor8	0.041667; 
set	BeamLiveLoadFloor9	0.041667; 
set	BeamLiveLoadFloor10	0.041667; 
set	BeamLiveLoadFloor11	0.041667; 
set	BeamLiveLoadFloor12	0.041667; 
set	BeamLiveLoadFloor13	0.041667; 
set	BeamLiveLoadFloor14	0.041667; 
set	BeamLiveLoadFloor15	0.041667; 
set	BeamLiveLoadFloor16	0.041667; 
set	BeamLiveLoadFloor17	0.041667; 
set	BeamLiveLoadFloor18	0.041667; 
set	BeamLiveLoadFloor19	0.041667; 
set	BeamLiveLoadFloor20	0.016667; 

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
set	LeaningColumnDeadLoadFloor15	1237.500000; 
set	LeaningColumnDeadLoadFloor16	1237.500000; 
set	LeaningColumnDeadLoadFloor17	1237.500000; 
set	LeaningColumnDeadLoadFloor18	1237.500000; 
set	LeaningColumnDeadLoadFloor19	1237.500000; 
set	LeaningColumnDeadLoadFloor20	1293.750000; 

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
set	LeaningColumnLiveLoadFloor16	562.500000; 
set	LeaningColumnLiveLoadFloor17	562.500000; 
set	LeaningColumnLiveLoadFloor18	562.500000; 
set	LeaningColumnLiveLoadFloor19	562.500000; 
set	LeaningColumnLiveLoadFloor20	562.500000; 

# Assign lateral load values caused by earthquake (kip)
set	LateralLoad	[list	0.625616	2.502464	5.630545	10.009857	15.640402	22.522179	30.655188	40.039429	50.674902	62.561608	75.699545	90.088715	105.729117	122.620751	140.763617	160.157716	180.803046	202.699609	236.113195];


# Load combinations:
# 101 Dead load only
# 102 Live load only
# 103 Earthquake load only
# 104 Gravity and earthquake (for calculation of drift)
pattern	Plain	104	Constant	{# Define uniform loads on beams

# Level2
eleLoad	-ele	2121221	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2221321	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2321421	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2421521	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 
eleLoad	-ele	2521621	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor2 - 0.5*$BeamLiveLoadFloor2]; 

# Level3
eleLoad	-ele	2131231	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2231331	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2331431	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2431531	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 
eleLoad	-ele	2531631	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor3 - 0.5*$BeamLiveLoadFloor3]; 

# Level4
eleLoad	-ele	2141241	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2241341	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2341441	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2441541	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 
eleLoad	-ele	2541641	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor4 - 0.5*$BeamLiveLoadFloor4]; 

# Level5
eleLoad	-ele	2151251	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2251351	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2351451	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2451551	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 
eleLoad	-ele	2551651	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor5 - 0.5*$BeamLiveLoadFloor5]; 

# Level6
eleLoad	-ele	2161261	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2261361	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2361461	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2461561	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 
eleLoad	-ele	2561661	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor6 - 0.5*$BeamLiveLoadFloor6]; 

# Level7
eleLoad	-ele	2171271	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2271371	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2371471	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2471571	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 
eleLoad	-ele	2571671	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor7 - 0.5*$BeamLiveLoadFloor7]; 

# Level8
eleLoad	-ele	2181281	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2281381	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2381481	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2481581	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 
eleLoad	-ele	2581681	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor8 - 0.5*$BeamLiveLoadFloor8]; 

# Level9
eleLoad	-ele	2191291	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2291391	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2391491	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2491591	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 
eleLoad	-ele	2591691	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor9 - 0.5*$BeamLiveLoadFloor9]; 

# Level10
eleLoad	-ele	211012101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 
eleLoad	-ele	221013101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 
eleLoad	-ele	231014101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 
eleLoad	-ele	241015101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 
eleLoad	-ele	251016101	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor10 - 0.5*$BeamLiveLoadFloor10]; 

# Level11
eleLoad	-ele	211112111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 
eleLoad	-ele	221113111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 
eleLoad	-ele	231114111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 
eleLoad	-ele	241115111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 
eleLoad	-ele	251116111	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor11 - 0.5*$BeamLiveLoadFloor11]; 

# Level12
eleLoad	-ele	211212121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 
eleLoad	-ele	221213121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 
eleLoad	-ele	231214121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 
eleLoad	-ele	241215121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 
eleLoad	-ele	251216121	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor12 - 0.5*$BeamLiveLoadFloor12]; 

# Level13
eleLoad	-ele	211312131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 
eleLoad	-ele	221313131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 
eleLoad	-ele	231314131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 
eleLoad	-ele	241315131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 
eleLoad	-ele	251316131	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor13 - 0.5*$BeamLiveLoadFloor13]; 

# Level14
eleLoad	-ele	211412141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 
eleLoad	-ele	221413141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 
eleLoad	-ele	231414141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 
eleLoad	-ele	241415141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 
eleLoad	-ele	251416141	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor14 - 0.5*$BeamLiveLoadFloor14]; 

# Level15
eleLoad	-ele	211512151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 
eleLoad	-ele	221513151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 
eleLoad	-ele	231514151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 
eleLoad	-ele	241515151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 
eleLoad	-ele	251516151	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor15 - 0.5*$BeamLiveLoadFloor15]; 

# Level16
eleLoad	-ele	211612161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 
eleLoad	-ele	221613161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 
eleLoad	-ele	231614161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 
eleLoad	-ele	241615161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 
eleLoad	-ele	251616161	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor16 - 0.5*$BeamLiveLoadFloor16]; 

# Level17
eleLoad	-ele	211712171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 
eleLoad	-ele	221713171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 
eleLoad	-ele	231714171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 
eleLoad	-ele	241715171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 
eleLoad	-ele	251716171	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor17 - 0.5*$BeamLiveLoadFloor17]; 

# Level18
eleLoad	-ele	211812181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 
eleLoad	-ele	221813181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 
eleLoad	-ele	231814181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 
eleLoad	-ele	241815181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 
eleLoad	-ele	251816181	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor18 - 0.5*$BeamLiveLoadFloor18]; 

# Level19
eleLoad	-ele	211912191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 
eleLoad	-ele	221913191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 
eleLoad	-ele	231914191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 
eleLoad	-ele	241915191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 
eleLoad	-ele	251916191	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor19 - 0.5*$BeamLiveLoadFloor19]; 

# Level20
eleLoad	-ele	212012201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 
eleLoad	-ele	222013201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 
eleLoad	-ele	232014201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 
eleLoad	-ele	242015201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 
eleLoad	-ele	252016201	-type	-beamUniform	[expr -(1.2+0.2*1.50)*$BeamDeadLoadFloor20 - 0.5*$BeamLiveLoadFloor20]; 


# Define point loads on leaning column
load	72	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor2 -0.5*$LeaningColumnLiveLoadFloor2]	0;
load	73	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor3 -0.5*$LeaningColumnLiveLoadFloor3]	0;
load	74	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor4 -0.5*$LeaningColumnLiveLoadFloor4]	0;
load	75	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor5 -0.5*$LeaningColumnLiveLoadFloor5]	0;
load	76	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor6 -0.5*$LeaningColumnLiveLoadFloor6]	0;
load	77	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor7 -0.5*$LeaningColumnLiveLoadFloor7]	0;
load	78	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor8 -0.5*$LeaningColumnLiveLoadFloor8]	0;
load	79	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor9 -0.5*$LeaningColumnLiveLoadFloor9]	0;
load	710	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor10 -0.5*$LeaningColumnLiveLoadFloor10]	0;
load	711	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor11 -0.5*$LeaningColumnLiveLoadFloor11]	0;
load	712	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor12 -0.5*$LeaningColumnLiveLoadFloor12]	0;
load	713	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor13 -0.5*$LeaningColumnLiveLoadFloor13]	0;
load	714	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor14 -0.5*$LeaningColumnLiveLoadFloor14]	0;
load	715	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor15 -0.5*$LeaningColumnLiveLoadFloor15]	0;
load	716	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor16 -0.5*$LeaningColumnLiveLoadFloor16]	0;
load	717	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor17 -0.5*$LeaningColumnLiveLoadFloor17]	0;
load	718	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor18 -0.5*$LeaningColumnLiveLoadFloor18]	0;
load	719	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor19 -0.5*$LeaningColumnLiveLoadFloor19]	0;
load	720	0	[expr -(1.2+0.2*1.50)*$LeaningColumnDeadLoadFloor20 -0.5*$LeaningColumnLiveLoadFloor20]	0;

# Define earthquake lateral loads
load	121	[lindex $LateralLoad 0]	0.0	0.0;	# Level2
load	131	[lindex $LateralLoad 1]	0.0	0.0;	# Level3
load	141	[lindex $LateralLoad 2]	0.0	0.0;	# Level4
load	151	[lindex $LateralLoad 3]	0.0	0.0;	# Level5
load	161	[lindex $LateralLoad 4]	0.0	0.0;	# Level6
load	171	[lindex $LateralLoad 5]	0.0	0.0;	# Level7
load	181	[lindex $LateralLoad 6]	0.0	0.0;	# Level8
load	191	[lindex $LateralLoad 7]	0.0	0.0;	# Level9
load	1101	[lindex $LateralLoad 8]	0.0	0.0;	# Level10
load	1111	[lindex $LateralLoad 9]	0.0	0.0;	# Level11
load	1121	[lindex $LateralLoad 10]	0.0	0.0;	# Level12
load	1131	[lindex $LateralLoad 11]	0.0	0.0;	# Level13
load	1141	[lindex $LateralLoad 12]	0.0	0.0;	# Level14
load	1151	[lindex $LateralLoad 13]	0.0	0.0;	# Level15
load	1161	[lindex $LateralLoad 14]	0.0	0.0;	# Level16
load	1171	[lindex $LateralLoad 15]	0.0	0.0;	# Level17
load	1181	[lindex $LateralLoad 16]	0.0	0.0;	# Level18
load	1191	[lindex $LateralLoad 17]	0.0	0.0;	# Level19
load	1201	[lindex $LateralLoad 18]	0.0	0.0;	# Level20


}
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Gravity and earthquake loads defined"