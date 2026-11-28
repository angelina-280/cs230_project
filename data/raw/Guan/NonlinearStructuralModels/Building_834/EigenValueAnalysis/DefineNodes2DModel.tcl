<<<<<<< HEAD
# This file will be used to define all nodes 
# Units: inch


# Set bay width and story height
set	BayWidth	[expr 30.00*12]; 
set	FirstStory	[expr 19.50*12]; 
set	TypicalStory	[expr 13.00*12]; 

# Set panel zone size as column depth and beam depth
# Level 1 
set	PanelSizeLevel1Column1	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column2	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column3	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column4	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column5	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column6	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
# Level 2 
set	PanelSizeLevel2Column1	[list 19.6 37.1];
set	PanelSizeLevel2Column2	[list 20.9 37.1];
set	PanelSizeLevel2Column3	[list 20.9 37.1];
set	PanelSizeLevel2Column4	[list 20.9 37.1];
set	PanelSizeLevel2Column5	[list 20.9 37.1];
set	PanelSizeLevel2Column6	[list 19.6 37.1];
# Level 3 
set	PanelSizeLevel3Column1	[list 19.6 37.1];
set	PanelSizeLevel3Column2	[list 20.9 37.1];
set	PanelSizeLevel3Column3	[list 20.9 37.1];
set	PanelSizeLevel3Column4	[list 20.9 37.1];
set	PanelSizeLevel3Column5	[list 20.9 37.1];
set	PanelSizeLevel3Column6	[list 19.6 37.1];
# Level 4 
set	PanelSizeLevel4Column1	[list 19.0 36.5];
set	PanelSizeLevel4Column2	[list 20.2 36.5];
set	PanelSizeLevel4Column3	[list 20.2 36.5];
set	PanelSizeLevel4Column4	[list 20.2 36.5];
set	PanelSizeLevel4Column5	[list 20.2 36.5];
set	PanelSizeLevel4Column6	[list 19.0 36.5];
# Level 5 
set	PanelSizeLevel5Column1	[list 19.0 36.5];
set	PanelSizeLevel5Column2	[list 20.2 36.5];
set	PanelSizeLevel5Column3	[list 20.2 36.5];
set	PanelSizeLevel5Column4	[list 20.2 36.5];
set	PanelSizeLevel5Column5	[list 20.2 36.5];
set	PanelSizeLevel5Column6	[list 19.0 36.5];
# Level 6 
set	PanelSizeLevel6Column1	[list 18.3 28.4];
set	PanelSizeLevel6Column2	[list 19.6 28.4];
set	PanelSizeLevel6Column3	[list 19.6 28.4];
set	PanelSizeLevel6Column4	[list 19.6 28.4];
set	PanelSizeLevel6Column5	[list 19.6 28.4];
set	PanelSizeLevel6Column6	[list 18.3 28.4];
# Level 7 
set	PanelSizeLevel7Column1	[list 18.3 28.4];
set	PanelSizeLevel7Column2	[list 19.6 28.4];
set	PanelSizeLevel7Column3	[list 19.6 28.4];
set	PanelSizeLevel7Column4	[list 19.6 28.4];
set	PanelSizeLevel7Column5	[list 19.6 28.4];
set	PanelSizeLevel7Column6	[list 18.3 28.4];
# Level 8 
set	PanelSizeLevel8Column1	[list 17.5 27.8];
set	PanelSizeLevel8Column2	[list 18.7 27.8];
set	PanelSizeLevel8Column3	[list 18.7 27.8];
set	PanelSizeLevel8Column4	[list 18.7 27.8];
set	PanelSizeLevel8Column5	[list 18.7 27.8];
set	PanelSizeLevel8Column6	[list 17.5 27.8];
# Level 9 
set	PanelSizeLevel9Column1	[list 17.5 27.8];
set	PanelSizeLevel9Column2	[list 18.7 27.8];
set	PanelSizeLevel9Column3	[list 18.7 27.8];
set	PanelSizeLevel9Column4	[list 18.7 27.8];
set	PanelSizeLevel9Column5	[list 18.7 27.8];
set	PanelSizeLevel9Column6	[list 17.5 27.8];
# Level 10 
set	PanelSizeLevel10Column1	[list 14.7 21.6];
set	PanelSizeLevel10Column2	[list 15.2 21.6];
set	PanelSizeLevel10Column3	[list 15.2 21.6];
set	PanelSizeLevel10Column4	[list 15.2 21.6];
set	PanelSizeLevel10Column5	[list 15.2 21.6];
set	PanelSizeLevel10Column6	[list 14.7 21.6];

# Set max number of columns (excluding leaning column) and floors (counting 1 for ground)
set	MaximumFloor	10; 
set	MaximumCol	6; 

# Define nodes for the frame 
# Level 1 
NodesAroundPanelZone	1	1	[expr 0*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	1	[expr 1*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	1	[expr 2*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	1	[expr 3*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	1	[expr 4*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	1	[expr 5*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column6	$MaximumFloor	$MaximumCol; 
# Level 2 
NodesAroundPanelZone	1	2	[expr 0*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	2	[expr 1*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	2	[expr 2*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	2	[expr 3*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	2	[expr 4*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	2	[expr 5*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column6	$MaximumFloor	$MaximumCol; 
# Level 3 
NodesAroundPanelZone	1	3	[expr 0*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	3	[expr 1*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	3	[expr 2*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	3	[expr 3*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	3	[expr 4*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	3	[expr 5*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column6	$MaximumFloor	$MaximumCol; 
# Level 4 
NodesAroundPanelZone	1	4	[expr 0*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	4	[expr 1*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	4	[expr 2*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	4	[expr 3*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	4	[expr 4*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	4	[expr 5*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column6	$MaximumFloor	$MaximumCol; 
# Level 5 
NodesAroundPanelZone	1	5	[expr 0*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	5	[expr 1*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	5	[expr 2*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	5	[expr 3*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	5	[expr 4*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	5	[expr 5*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column6	$MaximumFloor	$MaximumCol; 
# Level 6 
NodesAroundPanelZone	1	6	[expr 0*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	6	[expr 1*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	6	[expr 2*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	6	[expr 3*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	6	[expr 4*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	6	[expr 5*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column6	$MaximumFloor	$MaximumCol; 
# Level 7 
NodesAroundPanelZone	1	7	[expr 0*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	7	[expr 1*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	7	[expr 2*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	7	[expr 3*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	7	[expr 4*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	7	[expr 5*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column6	$MaximumFloor	$MaximumCol; 
# Level 8 
NodesAroundPanelZone	1	8	[expr 0*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	8	[expr 1*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	8	[expr 2*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	8	[expr 3*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	8	[expr 4*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	8	[expr 5*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column6	$MaximumFloor	$MaximumCol; 
# Level 9 
NodesAroundPanelZone	1	9	[expr 0*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	9	[expr 1*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	9	[expr 2*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	9	[expr 3*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	9	[expr 4*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	9	[expr 5*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column6	$MaximumFloor	$MaximumCol; 
# Level 10 
NodesAroundPanelZone	1	10	[expr 0*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	10	[expr 1*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	10	[expr 2*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	10	[expr 3*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	10	[expr 4*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	10	[expr 5*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column6	$MaximumFloor	$MaximumCol; 

puts "Nodes for frame defined" 

# Define nodes for leaning column 
node	 71	[expr 6*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory];	#Level 1
node	 72	[expr 6*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	#Level 2
node	 73	[expr 6*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory];	# Level 3
node	 74	[expr 6*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory];	# Level 4
node	 75	[expr 6*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory];	# Level 5
node	 76	[expr 6*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory];	# Level 6
node	 77	[expr 6*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory];	# Level 7
node	 78	[expr 6*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory];	# Level 8
node	 79	[expr 6*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory];	# Level 9
node	 710	[expr 6*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory];	# Level 10

puts "Nodes for leaning column defined" 

# Define extra nodes needed to define leaning column springs 
node	722	[expr 6*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	# Node below floor level 2
node	724	[expr 6*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	# Node above floor level 2
node	732	[expr 6*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory];	# Node below floor level 3
node	734	[expr 6*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory];	# Node above floor level 3
node	742	[expr 6*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory];	# Node below floor level 4
node	744	[expr 6*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory];	# Node above floor level 4
node	752	[expr 6*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory];	# Node below floor level 5
node	754	[expr 6*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory];	# Node above floor level 5
node	762	[expr 6*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory];	# Node below floor level 6
node	764	[expr 6*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory];	# Node above floor level 6
node	772	[expr 6*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory];	# Node below floor level 7
node	774	[expr 6*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory];	# Node above floor level 7
node	782	[expr 6*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory];	# Node below floor level 8
node	784	[expr 6*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory];	# Node above floor level 8
node	792	[expr 6*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory];	# Node below floor level 9
node	794	[expr 6*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory];	# Node above floor level 9
node	7102	[expr 6*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory];	# Node below floor level 10

puts "Extra nodes for leaning column springs defined"
=======
# This file will be used to define all nodes 
# Units: inch


# Set bay width and story height
set	BayWidth	[expr 30.00*12]; 
set	FirstStory	[expr 19.50*12]; 
set	TypicalStory	[expr 13.00*12]; 

# Set panel zone size as column depth and beam depth
# Level 1 
set	PanelSizeLevel1Column1	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column2	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column3	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column4	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column5	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
set	PanelSizeLevel1Column6	[list 0 0];# No panel zone on ground floor so using [0, 0] is okay
# Level 2 
set	PanelSizeLevel2Column1	[list 19.6 37.1];
set	PanelSizeLevel2Column2	[list 20.9 37.1];
set	PanelSizeLevel2Column3	[list 20.9 37.1];
set	PanelSizeLevel2Column4	[list 20.9 37.1];
set	PanelSizeLevel2Column5	[list 20.9 37.1];
set	PanelSizeLevel2Column6	[list 19.6 37.1];
# Level 3 
set	PanelSizeLevel3Column1	[list 19.6 37.1];
set	PanelSizeLevel3Column2	[list 20.9 37.1];
set	PanelSizeLevel3Column3	[list 20.9 37.1];
set	PanelSizeLevel3Column4	[list 20.9 37.1];
set	PanelSizeLevel3Column5	[list 20.9 37.1];
set	PanelSizeLevel3Column6	[list 19.6 37.1];
# Level 4 
set	PanelSizeLevel4Column1	[list 19.0 36.5];
set	PanelSizeLevel4Column2	[list 20.2 36.5];
set	PanelSizeLevel4Column3	[list 20.2 36.5];
set	PanelSizeLevel4Column4	[list 20.2 36.5];
set	PanelSizeLevel4Column5	[list 20.2 36.5];
set	PanelSizeLevel4Column6	[list 19.0 36.5];
# Level 5 
set	PanelSizeLevel5Column1	[list 19.0 36.5];
set	PanelSizeLevel5Column2	[list 20.2 36.5];
set	PanelSizeLevel5Column3	[list 20.2 36.5];
set	PanelSizeLevel5Column4	[list 20.2 36.5];
set	PanelSizeLevel5Column5	[list 20.2 36.5];
set	PanelSizeLevel5Column6	[list 19.0 36.5];
# Level 6 
set	PanelSizeLevel6Column1	[list 18.3 28.4];
set	PanelSizeLevel6Column2	[list 19.6 28.4];
set	PanelSizeLevel6Column3	[list 19.6 28.4];
set	PanelSizeLevel6Column4	[list 19.6 28.4];
set	PanelSizeLevel6Column5	[list 19.6 28.4];
set	PanelSizeLevel6Column6	[list 18.3 28.4];
# Level 7 
set	PanelSizeLevel7Column1	[list 18.3 28.4];
set	PanelSizeLevel7Column2	[list 19.6 28.4];
set	PanelSizeLevel7Column3	[list 19.6 28.4];
set	PanelSizeLevel7Column4	[list 19.6 28.4];
set	PanelSizeLevel7Column5	[list 19.6 28.4];
set	PanelSizeLevel7Column6	[list 18.3 28.4];
# Level 8 
set	PanelSizeLevel8Column1	[list 17.5 27.8];
set	PanelSizeLevel8Column2	[list 18.7 27.8];
set	PanelSizeLevel8Column3	[list 18.7 27.8];
set	PanelSizeLevel8Column4	[list 18.7 27.8];
set	PanelSizeLevel8Column5	[list 18.7 27.8];
set	PanelSizeLevel8Column6	[list 17.5 27.8];
# Level 9 
set	PanelSizeLevel9Column1	[list 17.5 27.8];
set	PanelSizeLevel9Column2	[list 18.7 27.8];
set	PanelSizeLevel9Column3	[list 18.7 27.8];
set	PanelSizeLevel9Column4	[list 18.7 27.8];
set	PanelSizeLevel9Column5	[list 18.7 27.8];
set	PanelSizeLevel9Column6	[list 17.5 27.8];
# Level 10 
set	PanelSizeLevel10Column1	[list 14.7 21.6];
set	PanelSizeLevel10Column2	[list 15.2 21.6];
set	PanelSizeLevel10Column3	[list 15.2 21.6];
set	PanelSizeLevel10Column4	[list 15.2 21.6];
set	PanelSizeLevel10Column5	[list 15.2 21.6];
set	PanelSizeLevel10Column6	[list 14.7 21.6];

# Set max number of columns (excluding leaning column) and floors (counting 1 for ground)
set	MaximumFloor	10; 
set	MaximumCol	6; 

# Define nodes for the frame 
# Level 1 
NodesAroundPanelZone	1	1	[expr 0*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	1	[expr 1*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	1	[expr 2*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	1	[expr 3*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	1	[expr 4*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	1	[expr 5*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column6	$MaximumFloor	$MaximumCol; 
# Level 2 
NodesAroundPanelZone	1	2	[expr 0*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	2	[expr 1*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	2	[expr 2*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	2	[expr 3*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	2	[expr 4*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	2	[expr 5*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column6	$MaximumFloor	$MaximumCol; 
# Level 3 
NodesAroundPanelZone	1	3	[expr 0*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	3	[expr 1*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	3	[expr 2*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	3	[expr 3*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	3	[expr 4*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	3	[expr 5*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory]	$PanelSizeLevel3Column6	$MaximumFloor	$MaximumCol; 
# Level 4 
NodesAroundPanelZone	1	4	[expr 0*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	4	[expr 1*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	4	[expr 2*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	4	[expr 3*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	4	[expr 4*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	4	[expr 5*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory]	$PanelSizeLevel4Column6	$MaximumFloor	$MaximumCol; 
# Level 5 
NodesAroundPanelZone	1	5	[expr 0*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	5	[expr 1*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	5	[expr 2*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	5	[expr 3*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	5	[expr 4*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	5	[expr 5*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory]	$PanelSizeLevel5Column6	$MaximumFloor	$MaximumCol; 
# Level 6 
NodesAroundPanelZone	1	6	[expr 0*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	6	[expr 1*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	6	[expr 2*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	6	[expr 3*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	6	[expr 4*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	6	[expr 5*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory]	$PanelSizeLevel6Column6	$MaximumFloor	$MaximumCol; 
# Level 7 
NodesAroundPanelZone	1	7	[expr 0*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	7	[expr 1*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	7	[expr 2*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	7	[expr 3*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	7	[expr 4*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	7	[expr 5*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory]	$PanelSizeLevel7Column6	$MaximumFloor	$MaximumCol; 
# Level 8 
NodesAroundPanelZone	1	8	[expr 0*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	8	[expr 1*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	8	[expr 2*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	8	[expr 3*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	8	[expr 4*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	8	[expr 5*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory]	$PanelSizeLevel8Column6	$MaximumFloor	$MaximumCol; 
# Level 9 
NodesAroundPanelZone	1	9	[expr 0*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	9	[expr 1*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	9	[expr 2*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	9	[expr 3*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	9	[expr 4*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	9	[expr 5*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory]	$PanelSizeLevel9Column6	$MaximumFloor	$MaximumCol; 
# Level 10 
NodesAroundPanelZone	1	10	[expr 0*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	10	[expr 1*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	10	[expr 2*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	10	[expr 3*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column4	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	5	10	[expr 4*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column5	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	6	10	[expr 5*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory]	$PanelSizeLevel10Column6	$MaximumFloor	$MaximumCol; 

puts "Nodes for frame defined" 

# Define nodes for leaning column 
node	 71	[expr 6*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory];	#Level 1
node	 72	[expr 6*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	#Level 2
node	 73	[expr 6*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory];	# Level 3
node	 74	[expr 6*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory];	# Level 4
node	 75	[expr 6*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory];	# Level 5
node	 76	[expr 6*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory];	# Level 6
node	 77	[expr 6*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory];	# Level 7
node	 78	[expr 6*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory];	# Level 8
node	 79	[expr 6*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory];	# Level 9
node	 710	[expr 6*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory];	# Level 10

puts "Nodes for leaning column defined" 

# Define extra nodes needed to define leaning column springs 
node	722	[expr 6*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	# Node below floor level 2
node	724	[expr 6*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	# Node above floor level 2
node	732	[expr 6*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory];	# Node below floor level 3
node	734	[expr 6*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory];	# Node above floor level 3
node	742	[expr 6*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory];	# Node below floor level 4
node	744	[expr 6*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory];	# Node above floor level 4
node	752	[expr 6*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory];	# Node below floor level 5
node	754	[expr 6*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory];	# Node above floor level 5
node	762	[expr 6*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory];	# Node below floor level 6
node	764	[expr 6*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory];	# Node above floor level 6
node	772	[expr 6*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory];	# Node below floor level 7
node	774	[expr 6*$BayWidth]	[expr 1*$FirstStory+5*$TypicalStory];	# Node above floor level 7
node	782	[expr 6*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory];	# Node below floor level 8
node	784	[expr 6*$BayWidth]	[expr 1*$FirstStory+6*$TypicalStory];	# Node above floor level 8
node	792	[expr 6*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory];	# Node below floor level 9
node	794	[expr 6*$BayWidth]	[expr 1*$FirstStory+7*$TypicalStory];	# Node above floor level 9
node	7102	[expr 6*$BayWidth]	[expr 1*$FirstStory+8*$TypicalStory];	# Node below floor level 10

puts "Extra nodes for leaning column springs defined"
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
