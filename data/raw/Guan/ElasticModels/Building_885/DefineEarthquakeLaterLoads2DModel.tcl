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
set	BeamDeadLoadFloor10	0.084375; 

# Assign uniform beam live load values (kip/inch)
set	BeamLiveLoadFloor2	0.062500; 
set	BeamLiveLoadFloor3	0.062500; 
set	BeamLiveLoadFloor4	0.062500; 
set	BeamLiveLoadFloor5	0.062500; 
set	BeamLiveLoadFloor6	0.062500; 
set	BeamLiveLoadFloor7	0.062500; 
set	BeamLiveLoadFloor8	0.062500; 
set	BeamLiveLoadFloor9	0.062500; 
set	BeamLiveLoadFloor10	0.025000; 

# Assign point dead load values on leaning column: kip
set	LeaningColumnDeadLoadFloor2	1237.500000; 
set	LeaningColumnDeadLoadFloor3	1237.500000; 
set	LeaningColumnDeadLoadFloor4	1237.500000; 
set	LeaningColumnDeadLoadFloor5	1237.500000; 
set	LeaningColumnDeadLoadFloor6	1237.500000; 
set	LeaningColumnDeadLoadFloor7	1237.500000; 
set	LeaningColumnDeadLoadFloor8	1237.500000; 
set	LeaningColumnDeadLoadFloor9	1237.500000; 
set	LeaningColumnDeadLoadFloor10	759.375000; 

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

# Assign lateral load values caused by earthquake (kip)
set	LateralLoad	[list	11.778062	23.584899	38.600629	56.565930	77.295565	100.647372	126.507110	154.779972	113.759211];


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
set	BeamDeadLoadFloor10	0.084375; 

# Assign uniform beam live load values (kip/inch)
set	BeamLiveLoadFloor2	0.062500; 
set	BeamLiveLoadFloor3	0.062500; 
set	BeamLiveLoadFloor4	0.062500; 
set	BeamLiveLoadFloor5	0.062500; 
set	BeamLiveLoadFloor6	0.062500; 
set	BeamLiveLoadFloor7	0.062500; 
set	BeamLiveLoadFloor8	0.062500; 
set	BeamLiveLoadFloor9	0.062500; 
set	BeamLiveLoadFloor10	0.025000; 

# Assign point dead load values on leaning column: kip
set	LeaningColumnDeadLoadFloor2	1237.500000; 
set	LeaningColumnDeadLoadFloor3	1237.500000; 
set	LeaningColumnDeadLoadFloor4	1237.500000; 
set	LeaningColumnDeadLoadFloor5	1237.500000; 
set	LeaningColumnDeadLoadFloor6	1237.500000; 
set	LeaningColumnDeadLoadFloor7	1237.500000; 
set	LeaningColumnDeadLoadFloor8	1237.500000; 
set	LeaningColumnDeadLoadFloor9	1237.500000; 
set	LeaningColumnDeadLoadFloor10	759.375000; 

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

# Assign lateral load values caused by earthquake (kip)
set	LateralLoad	[list	11.778062	23.584899	38.600629	56.565930	77.295565	100.647372	126.507110	154.779972	113.759211];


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

}
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Earthquake load defined"