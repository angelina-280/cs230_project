<<<<<<< HEAD
# This file will be used to define floor constraint 

set	ConstrainDOF	1;	# Nodes at same floor level have identical lateral displacement 

# Level 2 
equalDOF	121	221	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	121	321	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	121	421	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	121	521	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	121	621	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	121	72	$ConstrainDOF;	# Pier 1 to Leaning column

# Level 3 
equalDOF	131	231	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	131	331	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	131	431	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	131	531	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	131	631	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	131	73	$ConstrainDOF;	# Pier 1 to Leaning column

# Level 4 
equalDOF	141	241	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	141	341	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	141	441	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	141	541	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	141	641	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	141	74	$ConstrainDOF;	# Pier 1 to Leaning column

# Level 5 
equalDOF	151	251	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	151	351	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	151	451	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	151	551	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	151	651	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	151	75	$ConstrainDOF;	# Pier 1 to Leaning column

# Level 6 
equalDOF	161	261	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	161	361	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	161	461	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	161	561	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	161	661	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	161	76	$ConstrainDOF;	# Pier 1 to Leaning column

=======
# This file will be used to define floor constraint 

set	ConstrainDOF	1;	# Nodes at same floor level have identical lateral displacement 

# Level 2 
equalDOF	121	221	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	121	321	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	121	421	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	121	521	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	121	621	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	121	72	$ConstrainDOF;	# Pier 1 to Leaning column

# Level 3 
equalDOF	131	231	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	131	331	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	131	431	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	131	531	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	131	631	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	131	73	$ConstrainDOF;	# Pier 1 to Leaning column

# Level 4 
equalDOF	141	241	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	141	341	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	141	441	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	141	541	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	141	641	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	141	74	$ConstrainDOF;	# Pier 1 to Leaning column

# Level 5 
equalDOF	151	251	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	151	351	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	151	451	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	151	551	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	151	651	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	151	75	$ConstrainDOF;	# Pier 1 to Leaning column

# Level 6 
equalDOF	161	261	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	161	361	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	161	461	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	161	561	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	161	661	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	161	76	$ConstrainDOF;	# Pier 1 to Leaning column

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Floor constraint defined"