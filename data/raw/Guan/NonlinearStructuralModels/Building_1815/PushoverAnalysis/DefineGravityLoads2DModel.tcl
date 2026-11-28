<<<<<<< HEAD
# Define expected gravity loads


# Assign uniform beam dead load values (kip/inch)
set	BeamDeadLoadFloor2	0.062500; 
set	BeamDeadLoadFloor3	0.062500; 
set	BeamDeadLoadFloor4	0.062500; 
set	BeamDeadLoadFloor5	0.062500; 
set	BeamDeadLoadFloor6	0.062500; 
set	BeamDeadLoadFloor7	0.062500; 
set	BeamDeadLoadFloor8	0.062500; 
set	BeamDeadLoadFloor9	0.062500; 
set	BeamDeadLoadFloor10	0.062500; 
set	BeamDeadLoadFloor11	0.062500; 
set	BeamDeadLoadFloor12	0.062500; 
set	BeamDeadLoadFloor13	0.062500; 
set	BeamDeadLoadFloor14	0.062500; 
set	BeamDeadLoadFloor15	0.062500; 
set	BeamDeadLoadFloor16	0.062500; 
set	BeamDeadLoadFloor17	0.062500; 
set	BeamDeadLoadFloor18	0.062500; 
set	BeamDeadLoadFloor19	0.062500; 
set	BeamDeadLoadFloor20	0.143750; 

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
set	BeamLiveLoadFloor15	0.062500; 
set	BeamLiveLoadFloor16	0.062500; 
set	BeamLiveLoadFloor17	0.062500; 
set	BeamLiveLoadFloor18	0.062500; 
set	BeamLiveLoadFloor19	0.062500; 
set	BeamLiveLoadFloor20	0.025000; 

# Assign point dead load values on leaning column: kip
set	LeaningColumnDeadLoadFloor2	562.500000; 
set	LeaningColumnDeadLoadFloor3	562.500000; 
set	LeaningColumnDeadLoadFloor4	562.500000; 
set	LeaningColumnDeadLoadFloor5	562.500000; 
set	LeaningColumnDeadLoadFloor6	562.500000; 
set	LeaningColumnDeadLoadFloor7	562.500000; 
set	LeaningColumnDeadLoadFloor8	562.500000; 
set	LeaningColumnDeadLoadFloor9	562.500000; 
set	LeaningColumnDeadLoadFloor10	562.500000; 
set	LeaningColumnDeadLoadFloor11	562.500000; 
set	LeaningColumnDeadLoadFloor12	562.500000; 
set	LeaningColumnDeadLoadFloor13	562.500000; 
set	LeaningColumnDeadLoadFloor14	562.500000; 
set	LeaningColumnDeadLoadFloor15	562.500000; 
set	LeaningColumnDeadLoadFloor16	562.500000; 
set	LeaningColumnDeadLoadFloor17	562.500000; 
set	LeaningColumnDeadLoadFloor18	562.500000; 
set	LeaningColumnDeadLoadFloor19	562.500000; 
set	LeaningColumnDeadLoadFloor20	1293.750000; 

# Assign point live load values on leaning column: kip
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

# Define uniform loads on beams
# Load combinations:
# 104 Expected gravity loads: 1.05 DL + 0.25 LL
pattern	Plain	104	Constant	{

# Level2
eleLoad	-ele	2121221	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor2 - 0.25*$BeamLiveLoadFloor2];
eleLoad	-ele	2221321	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor2 - 0.25*$BeamLiveLoadFloor2];
eleLoad	-ele	2321421	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor2 - 0.25*$BeamLiveLoadFloor2];

# Level3
eleLoad	-ele	2131231	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor3 - 0.25*$BeamLiveLoadFloor3];
eleLoad	-ele	2231331	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor3 - 0.25*$BeamLiveLoadFloor3];
eleLoad	-ele	2331431	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor3 - 0.25*$BeamLiveLoadFloor3];

# Level4
eleLoad	-ele	2141241	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor4 - 0.25*$BeamLiveLoadFloor4];
eleLoad	-ele	2241341	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor4 - 0.25*$BeamLiveLoadFloor4];
eleLoad	-ele	2341441	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor4 - 0.25*$BeamLiveLoadFloor4];

# Level5
eleLoad	-ele	2151251	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor5 - 0.25*$BeamLiveLoadFloor5];
eleLoad	-ele	2251351	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor5 - 0.25*$BeamLiveLoadFloor5];
eleLoad	-ele	2351451	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor5 - 0.25*$BeamLiveLoadFloor5];

# Level6
eleLoad	-ele	2161261	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor6 - 0.25*$BeamLiveLoadFloor6];
eleLoad	-ele	2261361	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor6 - 0.25*$BeamLiveLoadFloor6];
eleLoad	-ele	2361461	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor6 - 0.25*$BeamLiveLoadFloor6];

# Level7
eleLoad	-ele	2171271	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor7 - 0.25*$BeamLiveLoadFloor7];
eleLoad	-ele	2271371	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor7 - 0.25*$BeamLiveLoadFloor7];
eleLoad	-ele	2371471	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor7 - 0.25*$BeamLiveLoadFloor7];

# Level8
eleLoad	-ele	2181281	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor8 - 0.25*$BeamLiveLoadFloor8];
eleLoad	-ele	2281381	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor8 - 0.25*$BeamLiveLoadFloor8];
eleLoad	-ele	2381481	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor8 - 0.25*$BeamLiveLoadFloor8];

# Level9
eleLoad	-ele	2191291	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor9 - 0.25*$BeamLiveLoadFloor9];
eleLoad	-ele	2291391	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor9 - 0.25*$BeamLiveLoadFloor9];
eleLoad	-ele	2391491	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor9 - 0.25*$BeamLiveLoadFloor9];

# Level10
eleLoad	-ele	211012101	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor10 - 0.25*$BeamLiveLoadFloor10];
eleLoad	-ele	221013101	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor10 - 0.25*$BeamLiveLoadFloor10];
eleLoad	-ele	231014101	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor10 - 0.25*$BeamLiveLoadFloor10];

# Level11
eleLoad	-ele	211112111	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor11 - 0.25*$BeamLiveLoadFloor11];
eleLoad	-ele	221113111	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor11 - 0.25*$BeamLiveLoadFloor11];
eleLoad	-ele	231114111	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor11 - 0.25*$BeamLiveLoadFloor11];

# Level12
eleLoad	-ele	211212121	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor12 - 0.25*$BeamLiveLoadFloor12];
eleLoad	-ele	221213121	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor12 - 0.25*$BeamLiveLoadFloor12];
eleLoad	-ele	231214121	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor12 - 0.25*$BeamLiveLoadFloor12];

# Level13
eleLoad	-ele	211312131	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor13 - 0.25*$BeamLiveLoadFloor13];
eleLoad	-ele	221313131	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor13 - 0.25*$BeamLiveLoadFloor13];
eleLoad	-ele	231314131	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor13 - 0.25*$BeamLiveLoadFloor13];

# Level14
eleLoad	-ele	211412141	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor14 - 0.25*$BeamLiveLoadFloor14];
eleLoad	-ele	221413141	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor14 - 0.25*$BeamLiveLoadFloor14];
eleLoad	-ele	231414141	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor14 - 0.25*$BeamLiveLoadFloor14];

# Level15
eleLoad	-ele	211512151	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor15 - 0.25*$BeamLiveLoadFloor15];
eleLoad	-ele	221513151	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor15 - 0.25*$BeamLiveLoadFloor15];
eleLoad	-ele	231514151	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor15 - 0.25*$BeamLiveLoadFloor15];

# Level16
eleLoad	-ele	211612161	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor16 - 0.25*$BeamLiveLoadFloor16];
eleLoad	-ele	221613161	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor16 - 0.25*$BeamLiveLoadFloor16];
eleLoad	-ele	231614161	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor16 - 0.25*$BeamLiveLoadFloor16];

# Level17
eleLoad	-ele	211712171	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor17 - 0.25*$BeamLiveLoadFloor17];
eleLoad	-ele	221713171	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor17 - 0.25*$BeamLiveLoadFloor17];
eleLoad	-ele	231714171	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor17 - 0.25*$BeamLiveLoadFloor17];

# Level18
eleLoad	-ele	211812181	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor18 - 0.25*$BeamLiveLoadFloor18];
eleLoad	-ele	221813181	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor18 - 0.25*$BeamLiveLoadFloor18];
eleLoad	-ele	231814181	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor18 - 0.25*$BeamLiveLoadFloor18];

# Level19
eleLoad	-ele	211912191	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor19 - 0.25*$BeamLiveLoadFloor19];
eleLoad	-ele	221913191	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor19 - 0.25*$BeamLiveLoadFloor19];
eleLoad	-ele	231914191	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor19 - 0.25*$BeamLiveLoadFloor19];

# Level20
eleLoad	-ele	212012201	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor20 - 0.25*$BeamLiveLoadFloor20];
eleLoad	-ele	222013201	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor20 - 0.25*$BeamLiveLoadFloor20];
eleLoad	-ele	232014201	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor20 - 0.25*$BeamLiveLoadFloor20];


# Define point loads on leaning column
load	52	0	[expr -1*$LeaningColumnDeadLoadFloor2 - 0.25*$LeaningColumnLiveLoadFloor2]	0;
load	53	0	[expr -1*$LeaningColumnDeadLoadFloor3 - 0.25*$LeaningColumnLiveLoadFloor3]	0;
load	54	0	[expr -1*$LeaningColumnDeadLoadFloor4 - 0.25*$LeaningColumnLiveLoadFloor4]	0;
load	55	0	[expr -1*$LeaningColumnDeadLoadFloor5 - 0.25*$LeaningColumnLiveLoadFloor5]	0;
load	56	0	[expr -1*$LeaningColumnDeadLoadFloor6 - 0.25*$LeaningColumnLiveLoadFloor6]	0;
load	57	0	[expr -1*$LeaningColumnDeadLoadFloor7 - 0.25*$LeaningColumnLiveLoadFloor7]	0;
load	58	0	[expr -1*$LeaningColumnDeadLoadFloor8 - 0.25*$LeaningColumnLiveLoadFloor8]	0;
load	59	0	[expr -1*$LeaningColumnDeadLoadFloor9 - 0.25*$LeaningColumnLiveLoadFloor9]	0;
load	510	0	[expr -1*$LeaningColumnDeadLoadFloor10 - 0.25*$LeaningColumnLiveLoadFloor10]	0;
load	511	0	[expr -1*$LeaningColumnDeadLoadFloor11 - 0.25*$LeaningColumnLiveLoadFloor11]	0;
load	512	0	[expr -1*$LeaningColumnDeadLoadFloor12 - 0.25*$LeaningColumnLiveLoadFloor12]	0;
load	513	0	[expr -1*$LeaningColumnDeadLoadFloor13 - 0.25*$LeaningColumnLiveLoadFloor13]	0;
load	514	0	[expr -1*$LeaningColumnDeadLoadFloor14 - 0.25*$LeaningColumnLiveLoadFloor14]	0;
load	515	0	[expr -1*$LeaningColumnDeadLoadFloor15 - 0.25*$LeaningColumnLiveLoadFloor15]	0;
load	516	0	[expr -1*$LeaningColumnDeadLoadFloor16 - 0.25*$LeaningColumnLiveLoadFloor16]	0;
load	517	0	[expr -1*$LeaningColumnDeadLoadFloor17 - 0.25*$LeaningColumnLiveLoadFloor17]	0;
load	518	0	[expr -1*$LeaningColumnDeadLoadFloor18 - 0.25*$LeaningColumnLiveLoadFloor18]	0;
load	519	0	[expr -1*$LeaningColumnDeadLoadFloor19 - 0.25*$LeaningColumnLiveLoadFloor19]	0;
load	520	0	[expr -1*$LeaningColumnDeadLoadFloor20 - 0.25*$LeaningColumnLiveLoadFloor20]	0;

}
=======
# Define expected gravity loads


# Assign uniform beam dead load values (kip/inch)
set	BeamDeadLoadFloor2	0.062500; 
set	BeamDeadLoadFloor3	0.062500; 
set	BeamDeadLoadFloor4	0.062500; 
set	BeamDeadLoadFloor5	0.062500; 
set	BeamDeadLoadFloor6	0.062500; 
set	BeamDeadLoadFloor7	0.062500; 
set	BeamDeadLoadFloor8	0.062500; 
set	BeamDeadLoadFloor9	0.062500; 
set	BeamDeadLoadFloor10	0.062500; 
set	BeamDeadLoadFloor11	0.062500; 
set	BeamDeadLoadFloor12	0.062500; 
set	BeamDeadLoadFloor13	0.062500; 
set	BeamDeadLoadFloor14	0.062500; 
set	BeamDeadLoadFloor15	0.062500; 
set	BeamDeadLoadFloor16	0.062500; 
set	BeamDeadLoadFloor17	0.062500; 
set	BeamDeadLoadFloor18	0.062500; 
set	BeamDeadLoadFloor19	0.062500; 
set	BeamDeadLoadFloor20	0.143750; 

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
set	BeamLiveLoadFloor15	0.062500; 
set	BeamLiveLoadFloor16	0.062500; 
set	BeamLiveLoadFloor17	0.062500; 
set	BeamLiveLoadFloor18	0.062500; 
set	BeamLiveLoadFloor19	0.062500; 
set	BeamLiveLoadFloor20	0.025000; 

# Assign point dead load values on leaning column: kip
set	LeaningColumnDeadLoadFloor2	562.500000; 
set	LeaningColumnDeadLoadFloor3	562.500000; 
set	LeaningColumnDeadLoadFloor4	562.500000; 
set	LeaningColumnDeadLoadFloor5	562.500000; 
set	LeaningColumnDeadLoadFloor6	562.500000; 
set	LeaningColumnDeadLoadFloor7	562.500000; 
set	LeaningColumnDeadLoadFloor8	562.500000; 
set	LeaningColumnDeadLoadFloor9	562.500000; 
set	LeaningColumnDeadLoadFloor10	562.500000; 
set	LeaningColumnDeadLoadFloor11	562.500000; 
set	LeaningColumnDeadLoadFloor12	562.500000; 
set	LeaningColumnDeadLoadFloor13	562.500000; 
set	LeaningColumnDeadLoadFloor14	562.500000; 
set	LeaningColumnDeadLoadFloor15	562.500000; 
set	LeaningColumnDeadLoadFloor16	562.500000; 
set	LeaningColumnDeadLoadFloor17	562.500000; 
set	LeaningColumnDeadLoadFloor18	562.500000; 
set	LeaningColumnDeadLoadFloor19	562.500000; 
set	LeaningColumnDeadLoadFloor20	1293.750000; 

# Assign point live load values on leaning column: kip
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

# Define uniform loads on beams
# Load combinations:
# 104 Expected gravity loads: 1.05 DL + 0.25 LL
pattern	Plain	104	Constant	{

# Level2
eleLoad	-ele	2121221	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor2 - 0.25*$BeamLiveLoadFloor2];
eleLoad	-ele	2221321	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor2 - 0.25*$BeamLiveLoadFloor2];
eleLoad	-ele	2321421	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor2 - 0.25*$BeamLiveLoadFloor2];

# Level3
eleLoad	-ele	2131231	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor3 - 0.25*$BeamLiveLoadFloor3];
eleLoad	-ele	2231331	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor3 - 0.25*$BeamLiveLoadFloor3];
eleLoad	-ele	2331431	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor3 - 0.25*$BeamLiveLoadFloor3];

# Level4
eleLoad	-ele	2141241	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor4 - 0.25*$BeamLiveLoadFloor4];
eleLoad	-ele	2241341	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor4 - 0.25*$BeamLiveLoadFloor4];
eleLoad	-ele	2341441	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor4 - 0.25*$BeamLiveLoadFloor4];

# Level5
eleLoad	-ele	2151251	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor5 - 0.25*$BeamLiveLoadFloor5];
eleLoad	-ele	2251351	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor5 - 0.25*$BeamLiveLoadFloor5];
eleLoad	-ele	2351451	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor5 - 0.25*$BeamLiveLoadFloor5];

# Level6
eleLoad	-ele	2161261	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor6 - 0.25*$BeamLiveLoadFloor6];
eleLoad	-ele	2261361	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor6 - 0.25*$BeamLiveLoadFloor6];
eleLoad	-ele	2361461	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor6 - 0.25*$BeamLiveLoadFloor6];

# Level7
eleLoad	-ele	2171271	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor7 - 0.25*$BeamLiveLoadFloor7];
eleLoad	-ele	2271371	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor7 - 0.25*$BeamLiveLoadFloor7];
eleLoad	-ele	2371471	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor7 - 0.25*$BeamLiveLoadFloor7];

# Level8
eleLoad	-ele	2181281	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor8 - 0.25*$BeamLiveLoadFloor8];
eleLoad	-ele	2281381	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor8 - 0.25*$BeamLiveLoadFloor8];
eleLoad	-ele	2381481	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor8 - 0.25*$BeamLiveLoadFloor8];

# Level9
eleLoad	-ele	2191291	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor9 - 0.25*$BeamLiveLoadFloor9];
eleLoad	-ele	2291391	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor9 - 0.25*$BeamLiveLoadFloor9];
eleLoad	-ele	2391491	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor9 - 0.25*$BeamLiveLoadFloor9];

# Level10
eleLoad	-ele	211012101	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor10 - 0.25*$BeamLiveLoadFloor10];
eleLoad	-ele	221013101	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor10 - 0.25*$BeamLiveLoadFloor10];
eleLoad	-ele	231014101	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor10 - 0.25*$BeamLiveLoadFloor10];

# Level11
eleLoad	-ele	211112111	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor11 - 0.25*$BeamLiveLoadFloor11];
eleLoad	-ele	221113111	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor11 - 0.25*$BeamLiveLoadFloor11];
eleLoad	-ele	231114111	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor11 - 0.25*$BeamLiveLoadFloor11];

# Level12
eleLoad	-ele	211212121	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor12 - 0.25*$BeamLiveLoadFloor12];
eleLoad	-ele	221213121	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor12 - 0.25*$BeamLiveLoadFloor12];
eleLoad	-ele	231214121	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor12 - 0.25*$BeamLiveLoadFloor12];

# Level13
eleLoad	-ele	211312131	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor13 - 0.25*$BeamLiveLoadFloor13];
eleLoad	-ele	221313131	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor13 - 0.25*$BeamLiveLoadFloor13];
eleLoad	-ele	231314131	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor13 - 0.25*$BeamLiveLoadFloor13];

# Level14
eleLoad	-ele	211412141	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor14 - 0.25*$BeamLiveLoadFloor14];
eleLoad	-ele	221413141	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor14 - 0.25*$BeamLiveLoadFloor14];
eleLoad	-ele	231414141	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor14 - 0.25*$BeamLiveLoadFloor14];

# Level15
eleLoad	-ele	211512151	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor15 - 0.25*$BeamLiveLoadFloor15];
eleLoad	-ele	221513151	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor15 - 0.25*$BeamLiveLoadFloor15];
eleLoad	-ele	231514151	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor15 - 0.25*$BeamLiveLoadFloor15];

# Level16
eleLoad	-ele	211612161	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor16 - 0.25*$BeamLiveLoadFloor16];
eleLoad	-ele	221613161	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor16 - 0.25*$BeamLiveLoadFloor16];
eleLoad	-ele	231614161	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor16 - 0.25*$BeamLiveLoadFloor16];

# Level17
eleLoad	-ele	211712171	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor17 - 0.25*$BeamLiveLoadFloor17];
eleLoad	-ele	221713171	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor17 - 0.25*$BeamLiveLoadFloor17];
eleLoad	-ele	231714171	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor17 - 0.25*$BeamLiveLoadFloor17];

# Level18
eleLoad	-ele	211812181	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor18 - 0.25*$BeamLiveLoadFloor18];
eleLoad	-ele	221813181	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor18 - 0.25*$BeamLiveLoadFloor18];
eleLoad	-ele	231814181	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor18 - 0.25*$BeamLiveLoadFloor18];

# Level19
eleLoad	-ele	211912191	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor19 - 0.25*$BeamLiveLoadFloor19];
eleLoad	-ele	221913191	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor19 - 0.25*$BeamLiveLoadFloor19];
eleLoad	-ele	231914191	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor19 - 0.25*$BeamLiveLoadFloor19];

# Level20
eleLoad	-ele	212012201	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor20 - 0.25*$BeamLiveLoadFloor20];
eleLoad	-ele	222013201	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor20 - 0.25*$BeamLiveLoadFloor20];
eleLoad	-ele	232014201	-type	-beamUniform	[expr -1.05*$BeamDeadLoadFloor20 - 0.25*$BeamLiveLoadFloor20];


# Define point loads on leaning column
load	52	0	[expr -1*$LeaningColumnDeadLoadFloor2 - 0.25*$LeaningColumnLiveLoadFloor2]	0;
load	53	0	[expr -1*$LeaningColumnDeadLoadFloor3 - 0.25*$LeaningColumnLiveLoadFloor3]	0;
load	54	0	[expr -1*$LeaningColumnDeadLoadFloor4 - 0.25*$LeaningColumnLiveLoadFloor4]	0;
load	55	0	[expr -1*$LeaningColumnDeadLoadFloor5 - 0.25*$LeaningColumnLiveLoadFloor5]	0;
load	56	0	[expr -1*$LeaningColumnDeadLoadFloor6 - 0.25*$LeaningColumnLiveLoadFloor6]	0;
load	57	0	[expr -1*$LeaningColumnDeadLoadFloor7 - 0.25*$LeaningColumnLiveLoadFloor7]	0;
load	58	0	[expr -1*$LeaningColumnDeadLoadFloor8 - 0.25*$LeaningColumnLiveLoadFloor8]	0;
load	59	0	[expr -1*$LeaningColumnDeadLoadFloor9 - 0.25*$LeaningColumnLiveLoadFloor9]	0;
load	510	0	[expr -1*$LeaningColumnDeadLoadFloor10 - 0.25*$LeaningColumnLiveLoadFloor10]	0;
load	511	0	[expr -1*$LeaningColumnDeadLoadFloor11 - 0.25*$LeaningColumnLiveLoadFloor11]	0;
load	512	0	[expr -1*$LeaningColumnDeadLoadFloor12 - 0.25*$LeaningColumnLiveLoadFloor12]	0;
load	513	0	[expr -1*$LeaningColumnDeadLoadFloor13 - 0.25*$LeaningColumnLiveLoadFloor13]	0;
load	514	0	[expr -1*$LeaningColumnDeadLoadFloor14 - 0.25*$LeaningColumnLiveLoadFloor14]	0;
load	515	0	[expr -1*$LeaningColumnDeadLoadFloor15 - 0.25*$LeaningColumnLiveLoadFloor15]	0;
load	516	0	[expr -1*$LeaningColumnDeadLoadFloor16 - 0.25*$LeaningColumnLiveLoadFloor16]	0;
load	517	0	[expr -1*$LeaningColumnDeadLoadFloor17 - 0.25*$LeaningColumnLiveLoadFloor17]	0;
load	518	0	[expr -1*$LeaningColumnDeadLoadFloor18 - 0.25*$LeaningColumnLiveLoadFloor18]	0;
load	519	0	[expr -1*$LeaningColumnDeadLoadFloor19 - 0.25*$LeaningColumnLiveLoadFloor19]	0;
load	520	0	[expr -1*$LeaningColumnDeadLoadFloor20 - 0.25*$LeaningColumnLiveLoadFloor20]	0;

}
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Expected gravity loads defined"