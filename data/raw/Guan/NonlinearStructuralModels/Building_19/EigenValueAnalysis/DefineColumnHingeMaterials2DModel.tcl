# This file will be used to define column hinge material models


# Story1Pier1
set	ColumnHingeMaterialStory1Pier1Tag	60001;
set	ColumnHingeMaterialStory1Pier1K0	4009807.6923;
set	ColumnHingeMaterialStory1Pier1As	0.0095;
set	ColumnHingeMaterialStory1Pier1My	49608.0000;
set	ColumnHingeMaterialStory1Pier1Lambda	16.7018;
set	ColumnHingeMaterialStory1Pier1ThetaP	0.0654;
set	ColumnHingeMaterialStory1Pier1ThetaPc	1.0354;
set	ColumnHingeMaterialStory1Pier1Residual	0.4000;
set	ColumnHingeMaterialStory1Pier1ThetaU	0.4000;
CreateIMKMaterial	$ColumnHingeMaterialStory1Pier1Tag	$ColumnHingeMaterialStory1Pier1K0	$n	$ColumnHingeMaterialStory1Pier1As	$ColumnHingeMaterialStory1Pier1My	$ColumnHingeMaterialStory1Pier1Lambda	$ColumnHingeMaterialStory1Pier1ThetaP	$ColumnHingeMaterialStory1Pier1ThetaPc	$ColumnHingeMaterialStory1Pier1Residual	$ColumnHingeMaterialStory1Pier1ThetaU;

# Story1Pier2
set	ColumnHingeMaterialStory1Pier2Tag	60002;
set	ColumnHingeMaterialStory1Pier2K0	4009807.6923;
set	ColumnHingeMaterialStory1Pier2As	0.0095;
set	ColumnHingeMaterialStory1Pier2My	49608.0000;
set	ColumnHingeMaterialStory1Pier2Lambda	16.7018;
set	ColumnHingeMaterialStory1Pier2ThetaP	0.0654;
set	ColumnHingeMaterialStory1Pier2ThetaPc	1.0354;
set	ColumnHingeMaterialStory1Pier2Residual	0.4000;
set	ColumnHingeMaterialStory1Pier2ThetaU	0.4000;
CreateIMKMaterial	$ColumnHingeMaterialStory1Pier2Tag	$ColumnHingeMaterialStory1Pier2K0	$n	$ColumnHingeMaterialStory1Pier2As	$ColumnHingeMaterialStory1Pier2My	$ColumnHingeMaterialStory1Pier2Lambda	$ColumnHingeMaterialStory1Pier2ThetaP	$ColumnHingeMaterialStory1Pier2ThetaPc	$ColumnHingeMaterialStory1Pier2Residual	$ColumnHingeMaterialStory1Pier2ThetaU;



puts "Column hinge materials defined"