# This file will be used to define beam hinge material models


# Level2Bay1
set	BeamHingeMaterialLevel2Bay1Tag	70001;
set	BeamHingeMaterialLevel2Bay1K0	12977500.0000;
set	BeamHingeMaterialLevel2Bay1As	0.0106;
set	BeamHingeMaterialLevel2Bay1My	58300.0000;
set	BeamHingeMaterialLevel2Bay1Lambda	1.4143;
set	BeamHingeMaterialLevel2Bay1ThetaP	0.0212;
set	BeamHingeMaterialLevel2Bay1ThetaPc	0.2186;
set	BeamHingeMaterialLevel2Bay1Residual	0.4000;
set	BeamHingeMaterialLevel2Bay1ThetaU	0.4000;
CreateIMKMaterial	$BeamHingeMaterialLevel2Bay1Tag	$BeamHingeMaterialLevel2Bay1K0	$n	$BeamHingeMaterialLevel2Bay1As	$BeamHingeMaterialLevel2Bay1My	$BeamHingeMaterialLevel2Bay1Lambda	$BeamHingeMaterialLevel2Bay1ThetaP	$BeamHingeMaterialLevel2Bay1ThetaPc	$BeamHingeMaterialLevel2Bay1Residual	$BeamHingeMaterialLevel2Bay1ThetaU;



puts "Beam hinge materials defined"