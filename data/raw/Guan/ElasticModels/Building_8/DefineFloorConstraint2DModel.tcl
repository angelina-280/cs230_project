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

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Floor constraint defined"