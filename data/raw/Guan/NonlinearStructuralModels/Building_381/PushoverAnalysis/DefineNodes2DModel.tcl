<<<<<<< HEAD
# This file will be used to define all nodes 
# Units: inch


# Set bay width and story height
set	BayWidth	[expr 30.00*12]; 
set	FirstStory	[expr 26.00*12]; 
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
set	PanelSizeLevel2Column1	[list 16.7 30.3];
set	PanelSizeLevel2Column2	[list 17.5 30.3];
set	PanelSizeLevel2Column3	[list 17.5 30.3];
set	PanelSizeLevel2Column4	[list 17.5 30.3];
set	PanelSizeLevel2Column5	[list 17.5 30.3];
set	PanelSizeLevel2Column6	[list 16.7 30.3];
# Level 3 
set	PanelSizeLevel3Column1	[list 16.7 30.3];
set	PanelSizeLevel3Column2	[list 17.5 30.3];
set	PanelSizeLevel3Column3	[list 17.5 30.3];
set	PanelSizeLevel3Column4	[list 17.5 30.3];
set	PanelSizeLevel3Column5	[list 17.5 30.3];
set	PanelSizeLevel3Column6	[list 16.7 30.3];
# Level 4 
set	PanelSizeLevel4Column1	[list 15.0 24.3];
set	PanelSizeLevel4Column2	[list 15.5 24.3];
set	PanelSizeLevel4Column3	[list 15.5 24.3];
set	PanelSizeLevel4Column4	[list 15.5 24.3];
set	PanelSizeLevel4Column5	[list 15.5 24.3];
set	PanelSizeLevel4Column6	[list 15.0 24.3];
# Level 5 
set	PanelSizeLevel5Column1	[list 15.0 24.3];
set	PanelSizeLevel5Column2	[list 15.5 24.3];
set	PanelSizeLevel5Column3	[list 15.5 24.3];
set	PanelSizeLevel5Column4	[list 15.5 24.3];
set	PanelSizeLevel5Column5	[list 15.5 24.3];
set	PanelSizeLevel5Column6	[list 15.0 24.3];
# Level 6 
set	PanelSizeLevel6Column1	[list 14.0 20.7];
set	PanelSizeLevel6Column2	[list 14.3 20.7];
set	PanelSizeLevel6Column3	[list 14.3 20.7];
set	PanelSizeLevel6Column4	[list 14.3 20.7];
set	PanelSizeLevel6Column5	[list 14.3 20.7];
set	PanelSizeLevel6Column6	[list 14.0 20.7];

# Set max number of columns (excluding leaning column) and floors (counting 1 for ground)
set	MaximumFloor	6; 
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

puts "Nodes for frame defined" 

# Define nodes for leaning column 
node	 71	[expr 6*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory];	#Level 1
node	 72	[expr 6*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	#Level 2
node	 73	[expr 6*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory];	# Level 3
node	 74	[expr 6*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory];	# Level 4
node	 75	[expr 6*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory];	# Level 5
node	 76	[expr 6*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory];	# Level 6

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

puts "Extra nodes for leaning column springs defined"
=======
# This file will be used to define all nodes 
# Units: inch


# Set bay width and story height
set	BayWidth	[expr 30.00*12]; 
set	FirstStory	[expr 26.00*12]; 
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
set	PanelSizeLevel2Column1	[list 16.7 30.3];
set	PanelSizeLevel2Column2	[list 17.5 30.3];
set	PanelSizeLevel2Column3	[list 17.5 30.3];
set	PanelSizeLevel2Column4	[list 17.5 30.3];
set	PanelSizeLevel2Column5	[list 17.5 30.3];
set	PanelSizeLevel2Column6	[list 16.7 30.3];
# Level 3 
set	PanelSizeLevel3Column1	[list 16.7 30.3];
set	PanelSizeLevel3Column2	[list 17.5 30.3];
set	PanelSizeLevel3Column3	[list 17.5 30.3];
set	PanelSizeLevel3Column4	[list 17.5 30.3];
set	PanelSizeLevel3Column5	[list 17.5 30.3];
set	PanelSizeLevel3Column6	[list 16.7 30.3];
# Level 4 
set	PanelSizeLevel4Column1	[list 15.0 24.3];
set	PanelSizeLevel4Column2	[list 15.5 24.3];
set	PanelSizeLevel4Column3	[list 15.5 24.3];
set	PanelSizeLevel4Column4	[list 15.5 24.3];
set	PanelSizeLevel4Column5	[list 15.5 24.3];
set	PanelSizeLevel4Column6	[list 15.0 24.3];
# Level 5 
set	PanelSizeLevel5Column1	[list 15.0 24.3];
set	PanelSizeLevel5Column2	[list 15.5 24.3];
set	PanelSizeLevel5Column3	[list 15.5 24.3];
set	PanelSizeLevel5Column4	[list 15.5 24.3];
set	PanelSizeLevel5Column5	[list 15.5 24.3];
set	PanelSizeLevel5Column6	[list 15.0 24.3];
# Level 6 
set	PanelSizeLevel6Column1	[list 14.0 20.7];
set	PanelSizeLevel6Column2	[list 14.3 20.7];
set	PanelSizeLevel6Column3	[list 14.3 20.7];
set	PanelSizeLevel6Column4	[list 14.3 20.7];
set	PanelSizeLevel6Column5	[list 14.3 20.7];
set	PanelSizeLevel6Column6	[list 14.0 20.7];

# Set max number of columns (excluding leaning column) and floors (counting 1 for ground)
set	MaximumFloor	6; 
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

puts "Nodes for frame defined" 

# Define nodes for leaning column 
node	 71	[expr 6*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory];	#Level 1
node	 72	[expr 6*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	#Level 2
node	 73	[expr 6*$BayWidth]	[expr 1*$FirstStory+1*$TypicalStory];	# Level 3
node	 74	[expr 6*$BayWidth]	[expr 1*$FirstStory+2*$TypicalStory];	# Level 4
node	 75	[expr 6*$BayWidth]	[expr 1*$FirstStory+3*$TypicalStory];	# Level 5
node	 76	[expr 6*$BayWidth]	[expr 1*$FirstStory+4*$TypicalStory];	# Level 6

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

puts "Extra nodes for leaning column springs defined"
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
