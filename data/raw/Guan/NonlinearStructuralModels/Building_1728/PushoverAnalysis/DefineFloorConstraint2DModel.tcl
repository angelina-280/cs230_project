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

# Level 3 
equalDOF	1311	2311	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1311	3311	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1311	4311	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1311	5311	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1311	6311	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1311	73	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 4 
equalDOF	1411	2411	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1411	3411	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1411	4411	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1411	5411	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1411	6411	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1411	74	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 5 
equalDOF	1511	2511	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1511	3511	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1511	4511	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1511	5511	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1511	6511	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1511	75	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 6 
equalDOF	1611	2611	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1611	3611	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1611	4611	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1611	5611	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1611	6611	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1611	76	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 7 
equalDOF	1711	2711	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1711	3711	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1711	4711	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1711	5711	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1711	6711	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1711	77	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 8 
equalDOF	1811	2811	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1811	3811	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1811	4811	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1811	5811	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1811	6811	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1811	78	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 9 
equalDOF	1911	2911	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1911	3911	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1911	4911	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1911	5911	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1911	6911	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1911	79	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 10 
equalDOF	11011	21011	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11011	31011	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11011	41011	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11011	51011	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11011	61011	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11011	710	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 11 
equalDOF	11111	21111	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11111	31111	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11111	41111	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11111	51111	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11111	61111	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11111	711	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 12 
equalDOF	11211	21211	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11211	31211	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11211	41211	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11211	51211	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11211	61211	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11211	712	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 13 
equalDOF	11311	21311	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11311	31311	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11311	41311	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11311	51311	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11311	61311	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11311	713	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 14 
equalDOF	11411	21411	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11411	31411	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11411	41411	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11411	51411	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11411	61411	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11411	714	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 15 
equalDOF	11511	21511	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11511	31511	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11511	41511	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11511	51511	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11511	61511	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11511	715	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 16 
equalDOF	11611	21611	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11611	31611	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11611	41611	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11611	51611	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11611	61611	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11611	716	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 17 
equalDOF	11711	21711	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11711	31711	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11711	41711	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11711	51711	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11711	61711	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11711	717	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 18 
equalDOF	11811	21811	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11811	31811	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11811	41811	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11811	51811	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11811	61811	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11811	718	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 19 
equalDOF	11911	21911	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11911	31911	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11911	41911	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11911	51911	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11911	61911	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11911	719	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 20 
equalDOF	12011	22011	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	12011	32011	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	12011	42011	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	12011	52011	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	12011	62011	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	12011	720	$ConstrainDOF;	#Pier 1 to Leaning column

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

# Level 3 
equalDOF	1311	2311	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1311	3311	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1311	4311	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1311	5311	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1311	6311	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1311	73	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 4 
equalDOF	1411	2411	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1411	3411	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1411	4411	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1411	5411	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1411	6411	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1411	74	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 5 
equalDOF	1511	2511	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1511	3511	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1511	4511	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1511	5511	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1511	6511	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1511	75	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 6 
equalDOF	1611	2611	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1611	3611	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1611	4611	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1611	5611	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1611	6611	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1611	76	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 7 
equalDOF	1711	2711	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1711	3711	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1711	4711	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1711	5711	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1711	6711	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1711	77	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 8 
equalDOF	1811	2811	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1811	3811	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1811	4811	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1811	5811	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1811	6811	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1811	78	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 9 
equalDOF	1911	2911	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	1911	3911	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	1911	4911	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	1911	5911	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	1911	6911	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	1911	79	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 10 
equalDOF	11011	21011	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11011	31011	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11011	41011	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11011	51011	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11011	61011	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11011	710	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 11 
equalDOF	11111	21111	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11111	31111	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11111	41111	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11111	51111	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11111	61111	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11111	711	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 12 
equalDOF	11211	21211	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11211	31211	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11211	41211	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11211	51211	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11211	61211	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11211	712	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 13 
equalDOF	11311	21311	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11311	31311	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11311	41311	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11311	51311	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11311	61311	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11311	713	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 14 
equalDOF	11411	21411	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11411	31411	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11411	41411	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11411	51411	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11411	61411	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11411	714	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 15 
equalDOF	11511	21511	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11511	31511	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11511	41511	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11511	51511	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11511	61511	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11511	715	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 16 
equalDOF	11611	21611	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11611	31611	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11611	41611	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11611	51611	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11611	61611	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11611	716	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 17 
equalDOF	11711	21711	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11711	31711	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11711	41711	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11711	51711	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11711	61711	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11711	717	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 18 
equalDOF	11811	21811	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11811	31811	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11811	41811	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11811	51811	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11811	61811	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11811	718	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 19 
equalDOF	11911	21911	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	11911	31911	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	11911	41911	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	11911	51911	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	11911	61911	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	11911	719	$ConstrainDOF;	#Pier 1 to Leaning column

# Level 20 
equalDOF	12011	22011	$ConstrainDOF;	# Pier 1 to Pier 2
equalDOF	12011	32011	$ConstrainDOF;	# Pier 1 to Pier 3
equalDOF	12011	42011	$ConstrainDOF;	# Pier 1 to Pier 4
equalDOF	12011	52011	$ConstrainDOF;	# Pier 1 to Pier 5
equalDOF	12011	62011	$ConstrainDOF;	# Pier 1 to Pier 6
equalDOF	12011	720	$ConstrainDOF;	#Pier 1 to Leaning column

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Floor constraint defined"