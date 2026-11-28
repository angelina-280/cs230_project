<<<<<<< HEAD
# This file will be used to source all files associating with recorders

# Creating Output Directory
file mkdir $dataDir;

# Go into data directory
cd $baseDir/$dataDir

# Creating all the sub-folders for different ground motion
file mkdir EQ_$eqNumber
cd $baseDir/$dataDir/EQ_$eqNumber

# Creating all the sub-folders for each ground motion under different intensities
file mkdir Scale_$scale
cd $baseDir/$dataDir/EQ_$eqNumber/Scale_$scale

# Creating all the sub-folders for different output quantities: story drift and acceleration
file mkdir NodeAccelerations
file mkdir StoryDrifts

# Source all the tcl files that define the output
cd $baseDir
source DefineNodeAccelerationRecorders2DModel.tcl

cd $baseDir
source DefineStoryDriftRecorders2DModel.tcl

cd $baseDir

=======
# This file will be used to source all files associating with recorders

# Creating Output Directory
file mkdir $dataDir;

# Go into data directory
cd $baseDir/$dataDir

# Creating all the sub-folders for different ground motion
file mkdir EQ_$eqNumber
cd $baseDir/$dataDir/EQ_$eqNumber

# Creating all the sub-folders for each ground motion under different intensities
file mkdir Scale_$scale
cd $baseDir/$dataDir/EQ_$eqNumber/Scale_$scale

# Creating all the sub-folders for different output quantities: story drift and acceleration
file mkdir NodeAccelerations
file mkdir StoryDrifts

# Source all the tcl files that define the output
cd $baseDir
source DefineNodeAccelerationRecorders2DModel.tcl

cd $baseDir
source DefineStoryDriftRecorders2DModel.tcl

cd $baseDir

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "All recorders defined"