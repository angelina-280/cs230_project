# This file will be used to define beam hinge material models


# Level2Bay1
set	BeamHingeMaterialLevel2Bay1Tag	70001;
set	BeamHingeMaterialLevel2Bay1K0	3451000.0000;
set	BeamHingeMaterialLevel2Bay1As	0.0112;
set	BeamHingeMaterialLevel2Bay1My	20935.0000;
set	BeamHingeMaterialLevel2Bay1Lambda	1.5516;
set	BeamHingeMaterialLevel2Bay1ThetaP	0.0271;
set	BeamHingeMaterialLevel2Bay1ThetaPc	0.2610;
set	BeamHingeMaterialLevel2Bay1Residual	0.4000;
set	BeamHingeMaterialLevel2Bay1ThetaU	0.4000;
CreateIMKMaterial	$BeamHingeMaterialLevel2Bay1Tag	$BeamHingeMaterialLevel2Bay1K0	$n	$BeamHingeMaterialLevel2Bay1As	$BeamHingeMaterialLevel2Bay1My	$BeamHingeMaterialLevel2Bay1Lambda	$BeamHingeMaterialLevel2Bay1ThetaP	$BeamHingeMaterialLevel2Bay1ThetaPc	$BeamHingeMaterialLevel2Bay1Residual	$BeamHingeMaterialLevel2Bay1ThetaU;



puts "Beam hinge materials defined"