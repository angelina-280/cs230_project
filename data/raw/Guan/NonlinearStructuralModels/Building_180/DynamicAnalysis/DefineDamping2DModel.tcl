<<<<<<< HEAD
# This file will be used to define damping

# A damping ratio of 2% is used for steel buildings
set	dampingRatio	0.02;
# Define the value for pi
set	pi	[expr 2.0*asin(1.0)];

# Defining damping parameters
set	omegaI	[expr (2.0*$pi) / $periodForRayleighDamping_1];
set	omegaJ	[expr (2.0*$pi) / $periodForRayleighDamping_2];
set	alpha0	[expr ($dampingRatio*2.0*$omegaI*$omegaJ) / ($omegaI+$omegaJ)];
set	alpha1	[expr ($dampingRatio*2.0) / ($omegaI+$omegaJ) * ($n+1.0) / $n];	 # (n+1.0)/n factor is because stiffness for elastic elements have been modified

# Assign damping to beam elements
region	1	-ele	2121221	2221321	2321421	2421521	2521621	2131231	2231331	2331431	2431531	2531631	2141241	2241341	2341441	2441541	2541641	2151251	2251351	2351451	2451551	2551651	2161261	2261361	2361461	2461561	2561661	-rayleigh	0.0	0.0	$alpha1	0.0;
# Assign damping to column elements
region	2	-ele	3111121	3211221	3311321	3411421	3511521	3611621	3121131	3221231	3321331	3421431	3521531	3621631	3131141	3231241	3331341	3431441	3531541	3631641	3141151	3241251	3341351	3441451	3541551	3641651	3151161	3251261	3351361	3451461	3551561	3651661	-rayleigh	0.0	0.0	$alpha1	0.0;
# Assign damping to nodes
region	3	-node	1211	2211	3211	4211	5211	6211	72	1311	2311	3311	4311	5311	6311	73	1411	2411	3411	4411	5411	6411	74	1511	2511	3511	4511	5511	6511	75	1611	2611	3611	4611	5611	6611	76	-rayleigh	$alpha0	0.0	0.0	0.0;

=======
# This file will be used to define damping

# A damping ratio of 2% is used for steel buildings
set	dampingRatio	0.02;
# Define the value for pi
set	pi	[expr 2.0*asin(1.0)];

# Defining damping parameters
set	omegaI	[expr (2.0*$pi) / $periodForRayleighDamping_1];
set	omegaJ	[expr (2.0*$pi) / $periodForRayleighDamping_2];
set	alpha0	[expr ($dampingRatio*2.0*$omegaI*$omegaJ) / ($omegaI+$omegaJ)];
set	alpha1	[expr ($dampingRatio*2.0) / ($omegaI+$omegaJ) * ($n+1.0) / $n];	 # (n+1.0)/n factor is because stiffness for elastic elements have been modified

# Assign damping to beam elements
region	1	-ele	2121221	2221321	2321421	2421521	2521621	2131231	2231331	2331431	2431531	2531631	2141241	2241341	2341441	2441541	2541641	2151251	2251351	2351451	2451551	2551651	2161261	2261361	2361461	2461561	2561661	-rayleigh	0.0	0.0	$alpha1	0.0;
# Assign damping to column elements
region	2	-ele	3111121	3211221	3311321	3411421	3511521	3611621	3121131	3221231	3321331	3421431	3521531	3621631	3131141	3231241	3331341	3431441	3531541	3631641	3141151	3241251	3341351	3441451	3541551	3641651	3151161	3251261	3351361	3451461	3551561	3651661	-rayleigh	0.0	0.0	$alpha1	0.0;
# Assign damping to nodes
region	3	-node	1211	2211	3211	4211	5211	6211	72	1311	2311	3311	4311	5311	6311	73	1411	2411	3411	4411	5411	6411	74	1511	2511	3511	4511	5511	6511	75	1611	2611	3611	4611	5611	6611	76	-rayleigh	$alpha0	0.0	0.0	0.0;

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
puts "Rayleigh damping defined"