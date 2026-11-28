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
# Level 2 
set	PanelSizeLevel2Column1	[list 15.5 21.8];
set	PanelSizeLevel2Column2	[list 16.4 21.8];
set	PanelSizeLevel2Column3	[list 16.4 21.8];
set	PanelSizeLevel2Column4	[list 15.5 21.8];

# Set max number of columns (excluding leaning column) and floors (counting 1 for ground)
set	MaximumFloor	2; 
set	MaximumCol	4; 

# Define nodes for the frame 
# Level 1 
NodesAroundPanelZone	1	1	[expr 0*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	1	[expr 1*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	1	[expr 2*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	1	[expr 3*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column4	$MaximumFloor	$MaximumCol; 
# Level 2 
NodesAroundPanelZone	1	2	[expr 0*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	2	[expr 1*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	2	[expr 2*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	2	[expr 3*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column4	$MaximumFloor	$MaximumCol; 

puts "Nodes for frame defined" 

# Define nodes for leaning column 
node	 51	[expr 4*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory];	#Level 1
node	 52	[expr 4*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	#Level 2

puts "Nodes for leaning column defined" 

# Define extra nodes needed to define leaning column springs 
node	522	[expr 4*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	# Node below floor level 2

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
# Level 2 
set	PanelSizeLevel2Column1	[list 15.5 21.8];
set	PanelSizeLevel2Column2	[list 16.4 21.8];
set	PanelSizeLevel2Column3	[list 16.4 21.8];
set	PanelSizeLevel2Column4	[list 15.5 21.8];

# Set max number of columns (excluding leaning column) and floors (counting 1 for ground)
set	MaximumFloor	2; 
set	MaximumCol	4; 

# Define nodes for the frame 
# Level 1 
NodesAroundPanelZone	1	1	[expr 0*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	1	[expr 1*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	1	[expr 2*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	1	[expr 3*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory]	$PanelSizeLevel1Column4	$MaximumFloor	$MaximumCol; 
# Level 2 
NodesAroundPanelZone	1	2	[expr 0*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column1	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	2	2	[expr 1*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column2	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	3	2	[expr 2*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column3	$MaximumFloor	$MaximumCol; 
NodesAroundPanelZone	4	2	[expr 3*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory]	$PanelSizeLevel2Column4	$MaximumFloor	$MaximumCol; 

puts "Nodes for frame defined" 

# Define nodes for leaning column 
node	 51	[expr 4*$BayWidth]	[expr 0*$FirstStory+0*$TypicalStory];	#Level 1
node	 52	[expr 4*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	#Level 2

puts "Nodes for leaning column defined" 

# Define extra nodes needed to define leaning column springs 
node	522	[expr 4*$BayWidth]	[expr 1*$FirstStory+0*$TypicalStory];	# Node below floor level 2

puts "Extra nodes for leaning column springs defined"
>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
