<<<<<<< HEAD
# Define gravity live loads


# Assign uniform beam dead load values (kip/inch)
set	BeamDeadLoadFloor2	0.133333; 
set	BeamDeadLoadFloor3	0.133333; 
set	BeamDeadLoadFloor4	0.133333; 
set	BeamDeadLoadFloor5	0.133333; 
set	BeamDeadLoadFloor6	0.133333; 
set	BeamDeadLoadFloor7	0.133333; 
set	BeamDeadLoadFloor8	0.133333; 
set	BeamDeadLoadFloor9	0.133333; 
set	BeamDeadLoadFloor10	0.133333; 
set	BeamDeadLoadFloor11	0.133333; 
set	BeamDeadLoadFloor12	0.133333; 
set	BeamDeadLoadFloor13	0.133333; 
set	BeamDeadLoadFloor14	0.133333; 
set	BeamDeadLoadFloor15	0.133333; 
set	BeamDeadLoadFloor16	0.133333; 
set	BeamDeadLoadFloor17	0.133333; 
set	BeamDeadLoadFloor18	0.133333; 
set	BeamDeadLoadFloor19	0.133333; 
set	BeamDeadLoadFloor20	0.112500; 

# Assign uniform beam live load values (kip/inch)
set	BeamLiveLoadFloor2	0.083333; 
set	BeamLiveLoadFloor3	0.083333; 
set	BeamLiveLoadFloor4	0.083333; 
set	BeamLiveLoadFloor5	0.083333; 
set	BeamLiveLoadFloor6	0.083333; 
set	BeamLiveLoadFloor7	0.083333; 
set	BeamLiveLoadFloor8	0.083333; 
set	BeamLiveLoadFloor9	0.083333; 
set	BeamLiveLoadFloor10	0.083333; 
set	BeamLiveLoadFloor11	0.083333; 
set	BeamLiveLoadFloor12	0.083333; 
set	BeamLiveLoadFloor13	0.083333; 
set	BeamLiveLoadFloor14	0.083333; 
set	BeamLiveLoadFloor15	0.083333; 
set	BeamLiveLoadFloor16	0.083333; 
set	BeamLiveLoadFloor17	0.083333; 
set	BeamLiveLoadFloor18	0.083333; 
set	BeamLiveLoadFloor19	0.083333; 
set	BeamLiveLoadFloor20	0.033333; 

# Assign point dead load values on leaning column: kip
set	LeaningColumnDeadLoadFloor2	900.000000; 
set	LeaningColumnDeadLoadFloor3	900.000000; 
set	LeaningColumnDeadLoadFloor4	900.000000; 
set	LeaningColumnDeadLoadFloor5	900.000000; 
set	LeaningColumnDeadLoadFloor6	900.000000; 
set	LeaningColumnDeadLoadFloor7	900.000000; 
set	LeaningColumnDeadLoadFloor8	900.000000; 
set	LeaningColumnDeadLoadFloor9	900.000000; 
set	LeaningColumnDeadLoadFloor10	900.000000; 
set	LeaningColumnDeadLoadFloor11	900.000000; 
set	LeaningColumnDeadLoadFloor12	900.000000; 
set	LeaningColumnDeadLoadFloor13	900.000000; 
set	LeaningColumnDeadLoadFloor14	900.000000; 
set	LeaningColumnDeadLoadFloor15	900.000000; 
set	LeaningColumnDeadLoadFloor16	900.000000; 
set	LeaningColumnDeadLoadFloor17	900.000000; 
set	LeaningColumnDeadLoadFloor18	900.000000; 
set	LeaningColumnDeadLoadFloor19	900.000000; 
set	LeaningColumnDeadLoadFloor20	759.375000; 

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
set	LateralLoad	[list	0.966657	2.685159	5.262912	8.699916	12.996171	18.151677	24.166434	31.040442	38.773701	47.366211	56.817972	67.128984	78.299247	90.328761	103.217526	116.965542	131.572809	147.039327	137.839299];


# Define uniform loads on beams
# Load combinations:
# 101 Dead load only
# 102 Live load only
# 103 Earthquake load only
# 104 Gravity and earthquake (for calculation of drift)
pattern	Plain	103	Linear	{

load	121	[lindex $LateralLoad 0] 0.0 0.0;	# Level2
load	131	[lindex $LateralLoad 1] 0.0 0.0;	# Level3
load	141	[lindex $LateralLoad 2] 0.0 0.0;	# Level4
load	151	[lindex $LateralLoad 3] 0.0 0.0;	# Level5
load	161	[lindex $LateralLoad 4] 0.0 0.0;	# Level6
load	171	[lindex $LateralLoad 5] 0.0 0.0;	# Level7
load	181	[lindex $LateralLoad 6] 0.0 0.0;	# Level8
load	191	[lindex $LateralLoad 7] 0.0 0.0;	# Level9
load	1101	[lindex $LateralLoad 8] 0.0 0.0;	# Level10
load	1111	[lindex $LateralLoad 9] 0.0 0.0;	# Level11
load	1121	[lindex $LateralLoad 10] 0.0 0.0;	# Level12
load	1131	[lindex $LateralLoad 11] 0.0 0.0;	# Level13
load	1141	[lindex $LateralLoad 12] 0.0 0.0;	# Level14
load	1151	[lindex $LateralLoad 13] 0.0 0.0;	# Level15
load	1161	[lindex $LateralLoad 14] 0.0 0.0;	# Level16
load	1171	[lindex $LateralLoad 15] 0.0 0.0;	# Level17
load	1181	[lindex $LateralLoad 16] 0.0 0.0;	# Level18
load	1191	[lindex $LateralLoad 17] 0.0 0.0;	# Level19
load	1201	[lindex $LateralLoad 18] 0.0 0.0;	# Level20

}
=======
# Define gravity live loads


# Assign uniform beam dead load values (kip/inch)
set	BeamDeadLoadFloor2	0.133333; 
set	BeamDeadLoadFloor3	0.133333; 
set	BeamDeadLoadFloor4	0.133333; 
set	BeamDeadLoadFloor5	0.133333; 
set	BeamDeadLoadFloor6	0.133333; 
set	BeamDeadLoadFloor7	0.133333; 
set	BeamDeadLoadFloor8	0.133333; 
set	BeamDeadLoadFloor9	0.133333; 
set	BeamDeadLoadFloor10	0.133333; 
set	BeamDeadLoadFloor11	0.133333; 
set	BeamDeadLoadFloor12	0.133333; 
set	BeamDeadLoadFloor13	0.133333; 
set	BeamDeadLoadFloor14	0.133333; 
set	BeamDeadLoadFloor15	0.133333; 
set	BeamDeadLoadFloor16	0.133333; 
set	BeamDeadLoadFloor17	0.133333; 
set	BeamDeadLoadFloor18	0.133333; 
set	BeamDeadLoadFloor19	0.133333; 
set	BeamDeadLoadFloor20	0.112500; 

# Assign uniform beam live load values (kip/inch)
set	BeamLiveLoadFloor2	0.083333; 
set	BeamLiveLoadFloor3	0.083333; 
set	BeamLiveLoadFloor4	0.083333; 
set	BeamLiveLoadFloor5	0.083333; 
set	BeamLiveLoadFloor6	0.083333; 
set	BeamLiveLoadFloor7	0.083333; 
set	BeamLiveLoadFloor8	0.083333; 
set	BeamLiveLoadFloor9	0.083333; 
set	BeamLiveLoadFloor10	0.083333; 
set	BeamLiveLoadFloor11	0.083333; 
set	BeamLiveLoadFloor12	0.083333; 
set	BeamLiveLoadFloor13	0.083333; 
set	BeamLiveLoadFloor14	0.083333; 
set	BeamLiveLoadFloor15	0.083333; 
set	BeamLiveLoadFloor16	0.083333; 
set	BeamLiveLoadFloor17	0.083333; 
set	BeamLiveLoadFloor18	0.083333; 
set	BeamLiveLoadFloor19	0.083333; 
set	BeamLiveLoadFloor20	0.033333; 

# Assign point dead load values on leaning column: kip
set	LeaningColumnDeadLoadFloor2	900.000000; 
set	LeaningColumnDeadLoadFloor3	900.000000; 
set	LeaningColumnDeadLoadFloor4	900.000000; 
set	LeaningColumnDeadLoadFloor5	900.000000; 
set	LeaningColumnDeadLoadFloor6	900.000000; 
set	LeaningColumnDeadLoadFloor7	900.000000; 
set	LeaningColumnDeadLoadFloor8	900.000000; 
set	LeaningColumnDeadLoadFloor9	900.000000; 
set	LeaningColumnDeadLoadFloor10	900.000000; 
set	LeaningColumnDeadLoadFloor11	900.000000; 
set	LeaningColumnDeadLoadFloor12	900.000000; 
set	LeaningColumnDeadLoadFloor13	900.000000; 
set	LeaningColumnDeadLoadFloor14	900.000000; 
set	LeaningColumnDeadLoadFloor15	900.000000; 
set	LeaningColumnDeadLoadFloor16	900.000000; 
set	LeaningColumnDeadLoadFloor17	900.000000; 
set	LeaningColumnDeadLoadFloor18	900.000000; 
set	LeaningColumnDeadLoadFloor19	900.000000; 
set	LeaningColumnDeadLoadFloor20	759.375000; 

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
set	LateralLoad	[list	0.966657	2.685159	5.262912	8.699916	12.996171	18.151677	24.166434	31.040442	38.773701	47.366211	56.817972	67.128984	78.299247	90.328761	103.217526	116.965542	131.572809	147.039327	137.839299];


# Define uniform loads on beams
# Load combinations:
# 101 Dead load only
# 102 Live load only
# 103 Earthquake load only
# 104 Gravity and earthquake (for calculation of drift)
pattern	Plain	103	Linear	{

load	121	[lindex $LateralLoad 0] 0.0 0.0;	# Level2
load	131	[lindex $LateralLoad 1] 0.0 0.0;	# Level3
load	141	[lindex $LateralLoad 2] 0.0 0.0;	# Level4
load	151	[lindex $LateralLoad 3] 0.0 0.0;	# Level5
load	161	[lindex $LateralLoad 4] 0.0 0.0;	# Level6
load	171	[lindex $LateralLoad 5] 0.0 0.0;	# Level7
load	181	[lindex $LateralLoad 6] 0.0 0.0;	# Level8
load	191	[lindex $LateralLoad 7] 0.0 0.0;	# Level9
load	1101	[lindex $LateralLoad 8] 0.0 0.0;	# Level10
load	1111	[lindex $LateralLoad 9] 0.0 0.0;	# Level11
load	1121	[lindex $LateralLoad 10] 0.0 0.0;	# Level12
load	1131	[lindex $LateralLoad 11] 0.0 0.0;	# Level13
load	1141	[lindex $LateralLoad 12] 0.0 0.0;	# Level14
load	1151	[lindex $LateralLoad 13] 0.0 0.0;	# Level15
load	1161	[lindex $LateralLoad 14] 0.0 0.0;	# Level16
load	1171	[lindex $LateralLoad 15] 0.0 0.0;	# Level17
load	1181	[lindex $LateralLoad 16] 0.0 0.0;	# Level18
load	1191	[lindex $LateralLoad 17] 0.0 0.0;	# Level19
load	1201	[lindex $LateralLoad 18] 0.0 0.0;	# Level20

}
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Earthquake load defined"