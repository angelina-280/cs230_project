<<<<<<< HEAD
# This file will be used to define columns 


# Define exterior column section sizes 
set	ExteriorColumnStory1	[SectionProperty W36X361]; 
set	ExteriorColumnStory2	[SectionProperty W36X361]; 
set	ExteriorColumnStory3	[SectionProperty W36X361]; 
set	ExteriorColumnStory4	[SectionProperty W36X232]; 
set	ExteriorColumnStory5	[SectionProperty W36X232]; 
set	ExteriorColumnStory6	[SectionProperty W36X232]; 
set	ExteriorColumnStory7	[SectionProperty W36X210]; 
set	ExteriorColumnStory8	[SectionProperty W36X210]; 
set	ExteriorColumnStory9	[SectionProperty W36X210]; 
set	ExteriorColumnStory10	[SectionProperty W33X221]; 
set	ExteriorColumnStory11	[SectionProperty W33X221]; 
set	ExteriorColumnStory12	[SectionProperty W33X221]; 
set	ExteriorColumnStory13	[SectionProperty W30X235]; 
set	ExteriorColumnStory14	[SectionProperty W30X235]; 
set	ExteriorColumnStory15	[SectionProperty W30X235]; 
set	ExteriorColumnStory16	[SectionProperty W30X173]; 
set	ExteriorColumnStory17	[SectionProperty W30X173]; 
set	ExteriorColumnStory18	[SectionProperty W30X173]; 
set	ExteriorColumnStory19	[SectionProperty W12X152]; 


# Define interior column section sizes 
set	InteriorColumnStory1	[SectionProperty W36X529]; 
set	InteriorColumnStory2	[SectionProperty W36X529]; 
set	InteriorColumnStory3	[SectionProperty W36X529]; 
set	InteriorColumnStory4	[SectionProperty W33X354]; 
set	InteriorColumnStory5	[SectionProperty W33X354]; 
set	InteriorColumnStory6	[SectionProperty W33X354]; 
set	InteriorColumnStory7	[SectionProperty W33X354]; 
set	InteriorColumnStory8	[SectionProperty W33X354]; 
set	InteriorColumnStory9	[SectionProperty W33X354]; 
set	InteriorColumnStory10	[SectionProperty W33X354]; 
set	InteriorColumnStory11	[SectionProperty W33X354]; 
set	InteriorColumnStory12	[SectionProperty W33X354]; 
set	InteriorColumnStory13	[SectionProperty W33X318]; 
set	InteriorColumnStory14	[SectionProperty W33X318]; 
set	InteriorColumnStory15	[SectionProperty W33X318]; 
set	InteriorColumnStory16	[SectionProperty W33X221]; 
set	InteriorColumnStory17	[SectionProperty W33X221]; 
set	InteriorColumnStory18	[SectionProperty W33X221]; 
set	InteriorColumnStory19	[SectionProperty W14X176]; 


# Define columns
# Story 1 
element	elasticBeamColumn	3111121	111	121	[lindex $ExteriorColumnStory1 2]	$Es	[lindex $ExteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3211221	211	221	[lindex $InteriorColumnStory1 2]	$Es	[lindex $InteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3311321	311	321	[lindex $InteriorColumnStory1 2]	$Es	[lindex $InteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3411421	411	421	[lindex $InteriorColumnStory1 2]	$Es	[lindex $InteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3511521	511	521	[lindex $InteriorColumnStory1 2]	$Es	[lindex $InteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3611621	611	621	[lindex $ExteriorColumnStory1 2]	$Es	[lindex $ExteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	371722	71	722	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 2 
element	elasticBeamColumn	3121131	121	131	[lindex $ExteriorColumnStory2 2]	$Es	[lindex $ExteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3221231	221	231	[lindex $InteriorColumnStory2 2]	$Es	[lindex $InteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3321331	321	331	[lindex $InteriorColumnStory2 2]	$Es	[lindex $InteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3421431	421	431	[lindex $InteriorColumnStory2 2]	$Es	[lindex $InteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3521531	521	531	[lindex $InteriorColumnStory2 2]	$Es	[lindex $InteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3621631	621	631	[lindex $ExteriorColumnStory2 2]	$Es	[lindex $ExteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3724732	724	732	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 3 
element	elasticBeamColumn	3131141	131	141	[lindex $ExteriorColumnStory3 2]	$Es	[lindex $ExteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3231241	231	241	[lindex $InteriorColumnStory3 2]	$Es	[lindex $InteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3331341	331	341	[lindex $InteriorColumnStory3 2]	$Es	[lindex $InteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3431441	431	441	[lindex $InteriorColumnStory3 2]	$Es	[lindex $InteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3531541	531	541	[lindex $InteriorColumnStory3 2]	$Es	[lindex $InteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3631641	631	641	[lindex $ExteriorColumnStory3 2]	$Es	[lindex $ExteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3734742	734	742	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 4 
element	elasticBeamColumn	3141151	141	151	[lindex $ExteriorColumnStory4 2]	$Es	[lindex $ExteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3241251	241	251	[lindex $InteriorColumnStory4 2]	$Es	[lindex $InteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3341351	341	351	[lindex $InteriorColumnStory4 2]	$Es	[lindex $InteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3441451	441	451	[lindex $InteriorColumnStory4 2]	$Es	[lindex $InteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3541551	541	551	[lindex $InteriorColumnStory4 2]	$Es	[lindex $InteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3641651	641	651	[lindex $ExteriorColumnStory4 2]	$Es	[lindex $ExteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3744752	744	752	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 5 
element	elasticBeamColumn	3151161	151	161	[lindex $ExteriorColumnStory5 2]	$Es	[lindex $ExteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3251261	251	261	[lindex $InteriorColumnStory5 2]	$Es	[lindex $InteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3351361	351	361	[lindex $InteriorColumnStory5 2]	$Es	[lindex $InteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3451461	451	461	[lindex $InteriorColumnStory5 2]	$Es	[lindex $InteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3551561	551	561	[lindex $InteriorColumnStory5 2]	$Es	[lindex $InteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3651661	651	661	[lindex $ExteriorColumnStory5 2]	$Es	[lindex $ExteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3754762	754	762	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 6 
element	elasticBeamColumn	3161171	161	171	[lindex $ExteriorColumnStory6 2]	$Es	[lindex $ExteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3261271	261	271	[lindex $InteriorColumnStory6 2]	$Es	[lindex $InteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3361371	361	371	[lindex $InteriorColumnStory6 2]	$Es	[lindex $InteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3461471	461	471	[lindex $InteriorColumnStory6 2]	$Es	[lindex $InteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3561571	561	571	[lindex $InteriorColumnStory6 2]	$Es	[lindex $InteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3661671	661	671	[lindex $ExteriorColumnStory6 2]	$Es	[lindex $ExteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3764772	764	772	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 7 
element	elasticBeamColumn	3171181	171	181	[lindex $ExteriorColumnStory7 2]	$Es	[lindex $ExteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3271281	271	281	[lindex $InteriorColumnStory7 2]	$Es	[lindex $InteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3371381	371	381	[lindex $InteriorColumnStory7 2]	$Es	[lindex $InteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3471481	471	481	[lindex $InteriorColumnStory7 2]	$Es	[lindex $InteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3571581	571	581	[lindex $InteriorColumnStory7 2]	$Es	[lindex $InteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3671681	671	681	[lindex $ExteriorColumnStory7 2]	$Es	[lindex $ExteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3774782	774	782	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 8 
element	elasticBeamColumn	3181191	181	191	[lindex $ExteriorColumnStory8 2]	$Es	[lindex $ExteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3281291	281	291	[lindex $InteriorColumnStory8 2]	$Es	[lindex $InteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3381391	381	391	[lindex $InteriorColumnStory8 2]	$Es	[lindex $InteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3481491	481	491	[lindex $InteriorColumnStory8 2]	$Es	[lindex $InteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3581591	581	591	[lindex $InteriorColumnStory8 2]	$Es	[lindex $InteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3681691	681	691	[lindex $ExteriorColumnStory8 2]	$Es	[lindex $ExteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3784792	784	792	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 9 
element	elasticBeamColumn	31911101	191	1101	[lindex $ExteriorColumnStory9 2]	$Es	[lindex $ExteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	32912101	291	2101	[lindex $InteriorColumnStory9 2]	$Es	[lindex $InteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	33913101	391	3101	[lindex $InteriorColumnStory9 2]	$Es	[lindex $InteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	34914101	491	4101	[lindex $InteriorColumnStory9 2]	$Es	[lindex $InteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	35915101	591	5101	[lindex $InteriorColumnStory9 2]	$Es	[lindex $InteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	36916101	691	6101	[lindex $ExteriorColumnStory9 2]	$Es	[lindex $ExteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	37947102	794	7102	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 10 
element	elasticBeamColumn	311011111	1101	1111	[lindex $ExteriorColumnStory10 2]	$Es	[lindex $ExteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	321012111	2101	2111	[lindex $InteriorColumnStory10 2]	$Es	[lindex $InteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	331013111	3101	3111	[lindex $InteriorColumnStory10 2]	$Es	[lindex $InteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	341014111	4101	4111	[lindex $InteriorColumnStory10 2]	$Es	[lindex $InteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	351015111	5101	5111	[lindex $InteriorColumnStory10 2]	$Es	[lindex $InteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	361016111	6101	6111	[lindex $ExteriorColumnStory10 2]	$Es	[lindex $ExteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	371047112	7104	7112	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 11 
element	elasticBeamColumn	311111121	1111	1121	[lindex $ExteriorColumnStory11 2]	$Es	[lindex $ExteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	321112121	2111	2121	[lindex $InteriorColumnStory11 2]	$Es	[lindex $InteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	331113121	3111	3121	[lindex $InteriorColumnStory11 2]	$Es	[lindex $InteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	341114121	4111	4121	[lindex $InteriorColumnStory11 2]	$Es	[lindex $InteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	351115121	5111	5121	[lindex $InteriorColumnStory11 2]	$Es	[lindex $InteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	361116121	6111	6121	[lindex $ExteriorColumnStory11 2]	$Es	[lindex $ExteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	371147122	7114	7122	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 12 
element	elasticBeamColumn	311211131	1121	1131	[lindex $ExteriorColumnStory12 2]	$Es	[lindex $ExteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	321212131	2121	2131	[lindex $InteriorColumnStory12 2]	$Es	[lindex $InteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	331213131	3121	3131	[lindex $InteriorColumnStory12 2]	$Es	[lindex $InteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	341214131	4121	4131	[lindex $InteriorColumnStory12 2]	$Es	[lindex $InteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	351215131	5121	5131	[lindex $InteriorColumnStory12 2]	$Es	[lindex $InteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	361216131	6121	6131	[lindex $ExteriorColumnStory12 2]	$Es	[lindex $ExteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	371247132	7124	7132	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 13 
element	elasticBeamColumn	311311141	1131	1141	[lindex $ExteriorColumnStory13 2]	$Es	[lindex $ExteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	321312141	2131	2141	[lindex $InteriorColumnStory13 2]	$Es	[lindex $InteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	331313141	3131	3141	[lindex $InteriorColumnStory13 2]	$Es	[lindex $InteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	341314141	4131	4141	[lindex $InteriorColumnStory13 2]	$Es	[lindex $InteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	351315141	5131	5141	[lindex $InteriorColumnStory13 2]	$Es	[lindex $InteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	361316141	6131	6141	[lindex $ExteriorColumnStory13 2]	$Es	[lindex $ExteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	371347142	7134	7142	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 14 
element	elasticBeamColumn	311411151	1141	1151	[lindex $ExteriorColumnStory14 2]	$Es	[lindex $ExteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	321412151	2141	2151	[lindex $InteriorColumnStory14 2]	$Es	[lindex $InteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	331413151	3141	3151	[lindex $InteriorColumnStory14 2]	$Es	[lindex $InteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	341414151	4141	4151	[lindex $InteriorColumnStory14 2]	$Es	[lindex $InteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	351415151	5141	5151	[lindex $InteriorColumnStory14 2]	$Es	[lindex $InteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	361416151	6141	6151	[lindex $ExteriorColumnStory14 2]	$Es	[lindex $ExteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	371447152	7144	7152	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 15 
element	elasticBeamColumn	311511161	1151	1161	[lindex $ExteriorColumnStory15 2]	$Es	[lindex $ExteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	321512161	2151	2161	[lindex $InteriorColumnStory15 2]	$Es	[lindex $InteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	331513161	3151	3161	[lindex $InteriorColumnStory15 2]	$Es	[lindex $InteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	341514161	4151	4161	[lindex $InteriorColumnStory15 2]	$Es	[lindex $InteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	351515161	5151	5161	[lindex $InteriorColumnStory15 2]	$Es	[lindex $InteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	361516161	6151	6161	[lindex $ExteriorColumnStory15 2]	$Es	[lindex $ExteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	371547162	7154	7162	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 16 
element	elasticBeamColumn	311611171	1161	1171	[lindex $ExteriorColumnStory16 2]	$Es	[lindex $ExteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	321612171	2161	2171	[lindex $InteriorColumnStory16 2]	$Es	[lindex $InteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	331613171	3161	3171	[lindex $InteriorColumnStory16 2]	$Es	[lindex $InteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	341614171	4161	4171	[lindex $InteriorColumnStory16 2]	$Es	[lindex $InteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	351615171	5161	5171	[lindex $InteriorColumnStory16 2]	$Es	[lindex $InteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	361616171	6161	6171	[lindex $ExteriorColumnStory16 2]	$Es	[lindex $ExteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	371647172	7164	7172	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 17 
element	elasticBeamColumn	311711181	1171	1181	[lindex $ExteriorColumnStory17 2]	$Es	[lindex $ExteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	321712181	2171	2181	[lindex $InteriorColumnStory17 2]	$Es	[lindex $InteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	331713181	3171	3181	[lindex $InteriorColumnStory17 2]	$Es	[lindex $InteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	341714181	4171	4181	[lindex $InteriorColumnStory17 2]	$Es	[lindex $InteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	351715181	5171	5181	[lindex $InteriorColumnStory17 2]	$Es	[lindex $InteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	361716181	6171	6181	[lindex $ExteriorColumnStory17 2]	$Es	[lindex $ExteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	371747182	7174	7182	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 18 
element	elasticBeamColumn	311811191	1181	1191	[lindex $ExteriorColumnStory18 2]	$Es	[lindex $ExteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	321812191	2181	2191	[lindex $InteriorColumnStory18 2]	$Es	[lindex $InteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	331813191	3181	3191	[lindex $InteriorColumnStory18 2]	$Es	[lindex $InteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	341814191	4181	4191	[lindex $InteriorColumnStory18 2]	$Es	[lindex $InteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	351815191	5181	5191	[lindex $InteriorColumnStory18 2]	$Es	[lindex $InteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	361816191	6181	6191	[lindex $ExteriorColumnStory18 2]	$Es	[lindex $ExteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	371847192	7184	7192	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 19 
element	elasticBeamColumn	311911201	1191	1201	[lindex $ExteriorColumnStory19 2]	$Es	[lindex $ExteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	321912201	2191	2201	[lindex $InteriorColumnStory19 2]	$Es	[lindex $InteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	331913201	3191	3201	[lindex $InteriorColumnStory19 2]	$Es	[lindex $InteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	341914201	4191	4201	[lindex $InteriorColumnStory19 2]	$Es	[lindex $InteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	351915201	5191	5201	[lindex $InteriorColumnStory19 2]	$Es	[lindex $InteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	361916201	6191	6201	[lindex $ExteriorColumnStory19 2]	$Es	[lindex $ExteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	371947202	7194	7202	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

=======
# This file will be used to define columns 


# Define exterior column section sizes 
set	ExteriorColumnStory1	[SectionProperty W36X361]; 
set	ExteriorColumnStory2	[SectionProperty W36X361]; 
set	ExteriorColumnStory3	[SectionProperty W36X361]; 
set	ExteriorColumnStory4	[SectionProperty W36X232]; 
set	ExteriorColumnStory5	[SectionProperty W36X232]; 
set	ExteriorColumnStory6	[SectionProperty W36X232]; 
set	ExteriorColumnStory7	[SectionProperty W36X210]; 
set	ExteriorColumnStory8	[SectionProperty W36X210]; 
set	ExteriorColumnStory9	[SectionProperty W36X210]; 
set	ExteriorColumnStory10	[SectionProperty W33X221]; 
set	ExteriorColumnStory11	[SectionProperty W33X221]; 
set	ExteriorColumnStory12	[SectionProperty W33X221]; 
set	ExteriorColumnStory13	[SectionProperty W30X235]; 
set	ExteriorColumnStory14	[SectionProperty W30X235]; 
set	ExteriorColumnStory15	[SectionProperty W30X235]; 
set	ExteriorColumnStory16	[SectionProperty W30X173]; 
set	ExteriorColumnStory17	[SectionProperty W30X173]; 
set	ExteriorColumnStory18	[SectionProperty W30X173]; 
set	ExteriorColumnStory19	[SectionProperty W12X152]; 


# Define interior column section sizes 
set	InteriorColumnStory1	[SectionProperty W36X529]; 
set	InteriorColumnStory2	[SectionProperty W36X529]; 
set	InteriorColumnStory3	[SectionProperty W36X529]; 
set	InteriorColumnStory4	[SectionProperty W33X354]; 
set	InteriorColumnStory5	[SectionProperty W33X354]; 
set	InteriorColumnStory6	[SectionProperty W33X354]; 
set	InteriorColumnStory7	[SectionProperty W33X354]; 
set	InteriorColumnStory8	[SectionProperty W33X354]; 
set	InteriorColumnStory9	[SectionProperty W33X354]; 
set	InteriorColumnStory10	[SectionProperty W33X354]; 
set	InteriorColumnStory11	[SectionProperty W33X354]; 
set	InteriorColumnStory12	[SectionProperty W33X354]; 
set	InteriorColumnStory13	[SectionProperty W33X318]; 
set	InteriorColumnStory14	[SectionProperty W33X318]; 
set	InteriorColumnStory15	[SectionProperty W33X318]; 
set	InteriorColumnStory16	[SectionProperty W33X221]; 
set	InteriorColumnStory17	[SectionProperty W33X221]; 
set	InteriorColumnStory18	[SectionProperty W33X221]; 
set	InteriorColumnStory19	[SectionProperty W14X176]; 


# Define columns
# Story 1 
element	elasticBeamColumn	3111121	111	121	[lindex $ExteriorColumnStory1 2]	$Es	[lindex $ExteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3211221	211	221	[lindex $InteriorColumnStory1 2]	$Es	[lindex $InteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3311321	311	321	[lindex $InteriorColumnStory1 2]	$Es	[lindex $InteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3411421	411	421	[lindex $InteriorColumnStory1 2]	$Es	[lindex $InteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3511521	511	521	[lindex $InteriorColumnStory1 2]	$Es	[lindex $InteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	3611621	611	621	[lindex $ExteriorColumnStory1 2]	$Es	[lindex $ExteriorColumnStory1 6]	$PDeltaTransf; 
element	elasticBeamColumn	371722	71	722	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 2 
element	elasticBeamColumn	3121131	121	131	[lindex $ExteriorColumnStory2 2]	$Es	[lindex $ExteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3221231	221	231	[lindex $InteriorColumnStory2 2]	$Es	[lindex $InteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3321331	321	331	[lindex $InteriorColumnStory2 2]	$Es	[lindex $InteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3421431	421	431	[lindex $InteriorColumnStory2 2]	$Es	[lindex $InteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3521531	521	531	[lindex $InteriorColumnStory2 2]	$Es	[lindex $InteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3621631	621	631	[lindex $ExteriorColumnStory2 2]	$Es	[lindex $ExteriorColumnStory2 6]	$PDeltaTransf; 
element	elasticBeamColumn	3724732	724	732	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 3 
element	elasticBeamColumn	3131141	131	141	[lindex $ExteriorColumnStory3 2]	$Es	[lindex $ExteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3231241	231	241	[lindex $InteriorColumnStory3 2]	$Es	[lindex $InteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3331341	331	341	[lindex $InteriorColumnStory3 2]	$Es	[lindex $InteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3431441	431	441	[lindex $InteriorColumnStory3 2]	$Es	[lindex $InteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3531541	531	541	[lindex $InteriorColumnStory3 2]	$Es	[lindex $InteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3631641	631	641	[lindex $ExteriorColumnStory3 2]	$Es	[lindex $ExteriorColumnStory3 6]	$PDeltaTransf; 
element	elasticBeamColumn	3734742	734	742	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 4 
element	elasticBeamColumn	3141151	141	151	[lindex $ExteriorColumnStory4 2]	$Es	[lindex $ExteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3241251	241	251	[lindex $InteriorColumnStory4 2]	$Es	[lindex $InteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3341351	341	351	[lindex $InteriorColumnStory4 2]	$Es	[lindex $InteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3441451	441	451	[lindex $InteriorColumnStory4 2]	$Es	[lindex $InteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3541551	541	551	[lindex $InteriorColumnStory4 2]	$Es	[lindex $InteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3641651	641	651	[lindex $ExteriorColumnStory4 2]	$Es	[lindex $ExteriorColumnStory4 6]	$PDeltaTransf; 
element	elasticBeamColumn	3744752	744	752	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 5 
element	elasticBeamColumn	3151161	151	161	[lindex $ExteriorColumnStory5 2]	$Es	[lindex $ExteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3251261	251	261	[lindex $InteriorColumnStory5 2]	$Es	[lindex $InteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3351361	351	361	[lindex $InteriorColumnStory5 2]	$Es	[lindex $InteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3451461	451	461	[lindex $InteriorColumnStory5 2]	$Es	[lindex $InteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3551561	551	561	[lindex $InteriorColumnStory5 2]	$Es	[lindex $InteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3651661	651	661	[lindex $ExteriorColumnStory5 2]	$Es	[lindex $ExteriorColumnStory5 6]	$PDeltaTransf; 
element	elasticBeamColumn	3754762	754	762	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 6 
element	elasticBeamColumn	3161171	161	171	[lindex $ExteriorColumnStory6 2]	$Es	[lindex $ExteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3261271	261	271	[lindex $InteriorColumnStory6 2]	$Es	[lindex $InteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3361371	361	371	[lindex $InteriorColumnStory6 2]	$Es	[lindex $InteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3461471	461	471	[lindex $InteriorColumnStory6 2]	$Es	[lindex $InteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3561571	561	571	[lindex $InteriorColumnStory6 2]	$Es	[lindex $InteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3661671	661	671	[lindex $ExteriorColumnStory6 2]	$Es	[lindex $ExteriorColumnStory6 6]	$PDeltaTransf; 
element	elasticBeamColumn	3764772	764	772	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 7 
element	elasticBeamColumn	3171181	171	181	[lindex $ExteriorColumnStory7 2]	$Es	[lindex $ExteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3271281	271	281	[lindex $InteriorColumnStory7 2]	$Es	[lindex $InteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3371381	371	381	[lindex $InteriorColumnStory7 2]	$Es	[lindex $InteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3471481	471	481	[lindex $InteriorColumnStory7 2]	$Es	[lindex $InteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3571581	571	581	[lindex $InteriorColumnStory7 2]	$Es	[lindex $InteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3671681	671	681	[lindex $ExteriorColumnStory7 2]	$Es	[lindex $ExteriorColumnStory7 6]	$PDeltaTransf; 
element	elasticBeamColumn	3774782	774	782	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 8 
element	elasticBeamColumn	3181191	181	191	[lindex $ExteriorColumnStory8 2]	$Es	[lindex $ExteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3281291	281	291	[lindex $InteriorColumnStory8 2]	$Es	[lindex $InteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3381391	381	391	[lindex $InteriorColumnStory8 2]	$Es	[lindex $InteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3481491	481	491	[lindex $InteriorColumnStory8 2]	$Es	[lindex $InteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3581591	581	591	[lindex $InteriorColumnStory8 2]	$Es	[lindex $InteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3681691	681	691	[lindex $ExteriorColumnStory8 2]	$Es	[lindex $ExteriorColumnStory8 6]	$PDeltaTransf; 
element	elasticBeamColumn	3784792	784	792	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 9 
element	elasticBeamColumn	31911101	191	1101	[lindex $ExteriorColumnStory9 2]	$Es	[lindex $ExteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	32912101	291	2101	[lindex $InteriorColumnStory9 2]	$Es	[lindex $InteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	33913101	391	3101	[lindex $InteriorColumnStory9 2]	$Es	[lindex $InteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	34914101	491	4101	[lindex $InteriorColumnStory9 2]	$Es	[lindex $InteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	35915101	591	5101	[lindex $InteriorColumnStory9 2]	$Es	[lindex $InteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	36916101	691	6101	[lindex $ExteriorColumnStory9 2]	$Es	[lindex $ExteriorColumnStory9 6]	$PDeltaTransf; 
element	elasticBeamColumn	37947102	794	7102	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 10 
element	elasticBeamColumn	311011111	1101	1111	[lindex $ExteriorColumnStory10 2]	$Es	[lindex $ExteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	321012111	2101	2111	[lindex $InteriorColumnStory10 2]	$Es	[lindex $InteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	331013111	3101	3111	[lindex $InteriorColumnStory10 2]	$Es	[lindex $InteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	341014111	4101	4111	[lindex $InteriorColumnStory10 2]	$Es	[lindex $InteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	351015111	5101	5111	[lindex $InteriorColumnStory10 2]	$Es	[lindex $InteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	361016111	6101	6111	[lindex $ExteriorColumnStory10 2]	$Es	[lindex $ExteriorColumnStory10 6]	$PDeltaTransf; 
element	elasticBeamColumn	371047112	7104	7112	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 11 
element	elasticBeamColumn	311111121	1111	1121	[lindex $ExteriorColumnStory11 2]	$Es	[lindex $ExteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	321112121	2111	2121	[lindex $InteriorColumnStory11 2]	$Es	[lindex $InteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	331113121	3111	3121	[lindex $InteriorColumnStory11 2]	$Es	[lindex $InteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	341114121	4111	4121	[lindex $InteriorColumnStory11 2]	$Es	[lindex $InteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	351115121	5111	5121	[lindex $InteriorColumnStory11 2]	$Es	[lindex $InteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	361116121	6111	6121	[lindex $ExteriorColumnStory11 2]	$Es	[lindex $ExteriorColumnStory11 6]	$PDeltaTransf; 
element	elasticBeamColumn	371147122	7114	7122	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 12 
element	elasticBeamColumn	311211131	1121	1131	[lindex $ExteriorColumnStory12 2]	$Es	[lindex $ExteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	321212131	2121	2131	[lindex $InteriorColumnStory12 2]	$Es	[lindex $InteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	331213131	3121	3131	[lindex $InteriorColumnStory12 2]	$Es	[lindex $InteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	341214131	4121	4131	[lindex $InteriorColumnStory12 2]	$Es	[lindex $InteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	351215131	5121	5131	[lindex $InteriorColumnStory12 2]	$Es	[lindex $InteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	361216131	6121	6131	[lindex $ExteriorColumnStory12 2]	$Es	[lindex $ExteriorColumnStory12 6]	$PDeltaTransf; 
element	elasticBeamColumn	371247132	7124	7132	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 13 
element	elasticBeamColumn	311311141	1131	1141	[lindex $ExteriorColumnStory13 2]	$Es	[lindex $ExteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	321312141	2131	2141	[lindex $InteriorColumnStory13 2]	$Es	[lindex $InteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	331313141	3131	3141	[lindex $InteriorColumnStory13 2]	$Es	[lindex $InteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	341314141	4131	4141	[lindex $InteriorColumnStory13 2]	$Es	[lindex $InteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	351315141	5131	5141	[lindex $InteriorColumnStory13 2]	$Es	[lindex $InteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	361316141	6131	6141	[lindex $ExteriorColumnStory13 2]	$Es	[lindex $ExteriorColumnStory13 6]	$PDeltaTransf; 
element	elasticBeamColumn	371347142	7134	7142	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 14 
element	elasticBeamColumn	311411151	1141	1151	[lindex $ExteriorColumnStory14 2]	$Es	[lindex $ExteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	321412151	2141	2151	[lindex $InteriorColumnStory14 2]	$Es	[lindex $InteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	331413151	3141	3151	[lindex $InteriorColumnStory14 2]	$Es	[lindex $InteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	341414151	4141	4151	[lindex $InteriorColumnStory14 2]	$Es	[lindex $InteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	351415151	5141	5151	[lindex $InteriorColumnStory14 2]	$Es	[lindex $InteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	361416151	6141	6151	[lindex $ExteriorColumnStory14 2]	$Es	[lindex $ExteriorColumnStory14 6]	$PDeltaTransf; 
element	elasticBeamColumn	371447152	7144	7152	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 15 
element	elasticBeamColumn	311511161	1151	1161	[lindex $ExteriorColumnStory15 2]	$Es	[lindex $ExteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	321512161	2151	2161	[lindex $InteriorColumnStory15 2]	$Es	[lindex $InteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	331513161	3151	3161	[lindex $InteriorColumnStory15 2]	$Es	[lindex $InteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	341514161	4151	4161	[lindex $InteriorColumnStory15 2]	$Es	[lindex $InteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	351515161	5151	5161	[lindex $InteriorColumnStory15 2]	$Es	[lindex $InteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	361516161	6151	6161	[lindex $ExteriorColumnStory15 2]	$Es	[lindex $ExteriorColumnStory15 6]	$PDeltaTransf; 
element	elasticBeamColumn	371547162	7154	7162	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 16 
element	elasticBeamColumn	311611171	1161	1171	[lindex $ExteriorColumnStory16 2]	$Es	[lindex $ExteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	321612171	2161	2171	[lindex $InteriorColumnStory16 2]	$Es	[lindex $InteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	331613171	3161	3171	[lindex $InteriorColumnStory16 2]	$Es	[lindex $InteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	341614171	4161	4171	[lindex $InteriorColumnStory16 2]	$Es	[lindex $InteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	351615171	5161	5171	[lindex $InteriorColumnStory16 2]	$Es	[lindex $InteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	361616171	6161	6171	[lindex $ExteriorColumnStory16 2]	$Es	[lindex $ExteriorColumnStory16 6]	$PDeltaTransf; 
element	elasticBeamColumn	371647172	7164	7172	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 17 
element	elasticBeamColumn	311711181	1171	1181	[lindex $ExteriorColumnStory17 2]	$Es	[lindex $ExteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	321712181	2171	2181	[lindex $InteriorColumnStory17 2]	$Es	[lindex $InteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	331713181	3171	3181	[lindex $InteriorColumnStory17 2]	$Es	[lindex $InteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	341714181	4171	4181	[lindex $InteriorColumnStory17 2]	$Es	[lindex $InteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	351715181	5171	5181	[lindex $InteriorColumnStory17 2]	$Es	[lindex $InteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	361716181	6171	6181	[lindex $ExteriorColumnStory17 2]	$Es	[lindex $ExteriorColumnStory17 6]	$PDeltaTransf; 
element	elasticBeamColumn	371747182	7174	7182	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 18 
element	elasticBeamColumn	311811191	1181	1191	[lindex $ExteriorColumnStory18 2]	$Es	[lindex $ExteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	321812191	2181	2191	[lindex $InteriorColumnStory18 2]	$Es	[lindex $InteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	331813191	3181	3191	[lindex $InteriorColumnStory18 2]	$Es	[lindex $InteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	341814191	4181	4191	[lindex $InteriorColumnStory18 2]	$Es	[lindex $InteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	351815191	5181	5191	[lindex $InteriorColumnStory18 2]	$Es	[lindex $InteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	361816191	6181	6191	[lindex $ExteriorColumnStory18 2]	$Es	[lindex $ExteriorColumnStory18 6]	$PDeltaTransf; 
element	elasticBeamColumn	371847192	7184	7192	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

# Story 19 
element	elasticBeamColumn	311911201	1191	1201	[lindex $ExteriorColumnStory19 2]	$Es	[lindex $ExteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	321912201	2191	2201	[lindex $InteriorColumnStory19 2]	$Es	[lindex $InteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	331913201	3191	3201	[lindex $InteriorColumnStory19 2]	$Es	[lindex $InteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	341914201	4191	4201	[lindex $InteriorColumnStory19 2]	$Es	[lindex $InteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	351915201	5191	5201	[lindex $InteriorColumnStory19 2]	$Es	[lindex $InteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	361916201	6191	6201	[lindex $ExteriorColumnStory19 2]	$Es	[lindex $ExteriorColumnStory19 6]	$PDeltaTransf; 
element	elasticBeamColumn	371947202	7194	7202	$AreaRigid	$Es	$IRigid	$PDeltaTransf; 

>>>>>>> 10774c617d568acfdc97dd6407c1920845e4eb31
# puts "Columns defined"