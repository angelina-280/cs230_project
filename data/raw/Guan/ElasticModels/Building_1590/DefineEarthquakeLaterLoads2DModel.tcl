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