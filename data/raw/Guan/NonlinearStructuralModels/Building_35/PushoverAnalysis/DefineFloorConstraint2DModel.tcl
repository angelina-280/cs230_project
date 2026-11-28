<<<<<<< HEAD
# This file will be used to define floor constraint 
# Nodes at same floor level have identical lateral displacement
# Select mid right node of each panel zone as the constrained node

set	ConstrainDOF	1;  # X-direction

# Level 2 
equalDOF	1211	2211	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1211	3211	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1211	4211	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1211	5211	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1211	6211	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1211	72	$ConstrainDOF;	#Pier 1 to Leaning column

=======
# This file will be used to define floor constraint 
# Nodes at same floor level have identical lateral displacement
# Select mid right node of each panel zone as the constrained node

set	ConstrainDOF	1;  # X-direction

# Level 2 
equalDOF	1211	2211	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1211	3211	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1211	4211	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1211	5211	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1211	6211	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1211	72	$ConstrainDOF;	#Pier 1 to Leaning column

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Floor constraint defined"