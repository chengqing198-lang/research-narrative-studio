## CMP-B01 · Test the implications of a forward model · molecular, structure, simulation

### Tactical pattern

12/12 papers give this move their highest design score. The cluster combines simulation with inventory. Its common title terms are molecular, structure, simulation.

### Corpus provenance

Parent CompAI-M01. Papers 12, positive 11, deficient 1, p_pos 91.7%. Venues: Copernicus gmd, Digital Twin, PLOS Computational Biology, PLOS ONE, eLife. 

### Step-by-Step Writing & Evidence Route

1. Name the system response implied by the model and its observable counterpart. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Use common forcing and initial conditions when comparing model variants. Check training information, model capacity and evaluation budget.
3. Vary one physical or behavioral assumption and validate the response against independent observations. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.
4. Order the exhibits from numerical convergence through mechanism perturbation to external comparison. For the supporting comparison, show effort and observations together before comparing strata or sites.
5. Identify parameter ranges and boundary conditions where the result changes. Show the admissible range, independent basis for the selected value and sensitivity across the range.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “test the implications of a forward model” and the exhibits can also document the observed distribution. Check the locked design against these cluster subjects: molecular, structure, simulation.

### Differentiation vs. sibling routes

CMP-B09 emphasizes compare alternatives on a common task with prediction evidence (neural, network). CMP-B13 emphasizes document the observed distribution with benchmark evidence (learning, deep).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 0, other positive 11, deficient 1. Positive-side observation: “This paper is valuable to be approved, because it presents an improved mechanical movement data acquisition method based on a multilayer neural network and machine vision, using circular visual markers coded with color blocks attached to equipments to acquire the mechanical movement data collection of physical equipment for digital twin, which make the algorithm of visual recognition simple and accurate.” (10.21956/digitaltwin.18716.r26843) Deficient-side observation: “The paper does not contain any comparisons, except for broad methological comparison which (see above) are not always accurate.” (10.5194/gmd-2022-83-RC2)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 0; high-cited 0. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference. “The paper does not contain any comparisons, except for broad methological comparison which (see above) are not always accurate.” (10.5194/gmd-2022-83-RC2)
- **cluster** · A parameter or threshold choice may determine the reported result. Show the admissible range, independent basis for the selected value and sensitivity across the range. “As a result, it contains many, many ad-hoc choices and tuning parameters that I would not know how they extend to other cases.” (10.5194/gmd-2022-83-RC2)
- **cluster** · The available description may leave a consequential analytical choice unspecified. Provide input versions, decision rules and one replay that reproduces a reported exhibit. “The method will be adopted for modeling facies in oilfield.In my opinion the paper is excellent and should be accepted if some comments are addressed: 1.The cross section for global structure is parallel,why? is it sufficient for the reproduction of the characteristics .In another direction,the structure may be different, how to reproduce in 3D space with DANN? please clarify 2.The small structue is reproduced with the constrain of trenches to update the initial global structure. is it a 3D template for comparison.How to guarantee the consistency between the global stuctures and the local trenches.” (10.5194/gmd-2022-83-RC1)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss reproducibility. Provide input versions, decision rules and one replay that reproduces a reported exhibit.

Reject/Incomplete · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

## CMP-B02 · Establish whether an evidence resource is reusable · detection, learning, using

### Tactical pattern

36/36 papers give this move their highest design score. The cluster combines resource with benchmark. Its common title terms are detection, learning, using.

### Corpus provenance

Parent CompAI-M02. Papers 36, positive 16, deficient 20, p_pos 44.4%. Venues: Copernicus essd, Copernicus gmd, F1000Research, Open Research Europe, PLOS ONE, PLOS One, Wellcome Open Research, eLife. 

### Step-by-Step Writing & Evidence Route

1. Identify the reusable object and the decision a second user must reproduce. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Document provenance, inclusion criteria, transformations and the version of the comparison resource. Check training information, model capacity and evaluation budget.
3. Validate a sample against independent records and quantify systematic omissions. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.
4. Show the schema, one worked replay and a held-out application with its error. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. Specify the update interval, known gaps and an acceptance test for new users. Name the tested settings and isolate one transfer comparison before broadening the claim.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “establish whether an evidence resource is reusable” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: detection, learning, using.

### Differentiation vs. sibling routes

CMP-B09 emphasizes compare alternatives on a common task with prediction evidence (neural, network). CMP-B07 emphasizes calibrate an observation against an independent ruler with stratification evidence (using maldi-tof, recommender using).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 1, other positive 15, deficient 20. Positive-side observation: “I agree that especially the documentation is important and the authors have done a good job here, while also trying their best to make their code accessible by providing easy-to-use but relevant examples.” (10.21956/openreseurope.17559.r36893) Deficient-side observation: “The fact that FASDD has a better performance than FASDD_CV and FASDD_RS is not enough by itself, without enough context about the evaluation setup that makes it a fair comparison.” (10.5194/essd-2022-394-RC3)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 1; high-cited 3. Top: “I agree that especially the documentation is important and the authors have done a good job here, while also trying their best to make their code accessible by providing easy-to-use but relevant examples.” (10.21956/openreseurope.17559.r36893) High-cited: “Table 8 - Major Revision Needed: Table 8 presents important findings that compare various methods and their associated accuracies.” (10.1371/journal.pone.0324293.r006)

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference. “The fact that FASDD has a better performance than FASDD_CV and FASDD_RS is not enough by itself, without enough context about the evaluation setup that makes it a fair comparison.” (10.5194/essd-2022-394-RC3)
- **cluster** · The application claim extends past the settings represented in the evidence. Name the tested settings and isolate one transfer comparison before broadening the claim. “To build confidence among users, the authors should perform and present comparative analyses from different perspectives, demonstrating the strengths and potential limitations of their dataset against established reference datasets.” (10.5194/essd-2024-229-RC1)
- **cluster** · The available description may leave a consequential analytical choice unspecified. Provide input versions, decision rules and one replay that reproduces a reported exhibit. “For example, Visual Studio is described as not necessary, yet the tutorial demonstrates the workflow entirely within that environment, so it may be challenging for a user to follow along without that.” (10.7554/eLife.111308.sa2)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss baseline. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

Reject/Incomplete · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

## CMP-B03 · Test predictive transfer against an incumbent · learning, machine, prediction

### Tactical pattern

63/63 papers give this move their highest design score. The cluster combines prediction with benchmark. Its common title terms are learning, machine, prediction.

### Corpus provenance

Parent CompAI-M03. Papers 63, positive 43, deficient 20, p_pos 68.3%. Venues: Copernicus egusphere, Copernicus gmd, F1000Research, Materials Open Research, Open Research Europe, PLOS Biology, PLOS Computational Biology, PLOS ONE, PLOS One, PLoS ONE, Wellcome Open Research, eLife. 

### Step-by-Step Writing & Evidence Route

1. Specify the prediction target, horizon and information available at use time. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Choose an incumbent that has the same inputs, tuning access and prediction horizon. Check training information, model capacity and evaluation budget.
3. Hold out entire deployment units and fit all preprocessing on the training partition. Reserve independent units, document preprocessing boundaries and compare with an external observation.
4. Show typical error, the paired improvement and performance on the least represented units. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. Report failure conditions and the minimum improvement required for the proposed use. Provide input versions, decision rules and one replay that reproduces a reported exhibit.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “test predictive transfer against an incumbent” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: learning, machine, prediction.

### Differentiation vs. sibling routes

CMP-B15 emphasizes test predictive transfer against an incumbent with benchmark evidence (prediction, learning). CMP-B10 emphasizes test predictive transfer against an incumbent with survey evidence (machine, machine learning).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 7, other positive 36, deficient 20. Positive-side observation: “They performed a comprehensive comparison of the methods, based on the consideration of four de novo proteins whose structures were studied experimentally and carefully evaluated the influence of the chosen parameters.” (10.5256/f1000research.143204.r168292) Deficient-side observation: “The way cross-validation is currently implemented does not allow detailed control over individual folds, which is sometimes useful.” (10.5256/f1000research.10664.r18380)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 7; high-cited 3. Top: “They performed a comprehensive comparison of the methods, based on the consideration of four de novo proteins whose structures were studied experimentally and carefully evaluated the influence of the chosen parameters.” (10.5256/f1000research.143204.r168292) High-cited: No attributable passage matched the extraction rule in this stratum.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The validation may reuse information from model construction. Reserve independent units, document preprocessing boundaries and compare with an external observation. “The way cross-validation is currently implemented does not allow detailed control over individual folds, which is sometimes useful.” (10.5256/f1000research.10664.r18380)
- **cluster** · The available description may leave a consequential analytical choice unspecified. Provide input versions, decision rules and one replay that reproduces a reported exhibit. “However, other than gesturing at “confidence rating” and “evidence” possibly provided by such a workflow, it is unclear how such a strategy could address the significant issues raise.” (10.21956/wellcomeopenres.22146.r68632)
- **cluster** · The measurement may respond to a different quantity or operating condition. Check the measurement against an independently acquired reference across its operating range. “Instrument type, calibration and instrument changes over time are not even mentioned (but expected for such a long measurement period).” (10.5194/egusphere-2024-439-RC2)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss reproducibility. Provide input versions, decision rules and one replay that reproduces a reported exhibit.

Reject/Incomplete · The validation may reuse information from model construction. Reserve independent units, document preprocessing boundaries and compare with an external observation.

## CMP-B04 · Isolate a proposed mechanism · neural, network, pathway

### Tactical pattern

41/41 papers give this move their highest design score. The cluster combines mechanism with benchmark. Its common title terms are neural, network, pathway.

### Corpus provenance

Parent CompAI-M04. Papers 41, positive 31, deficient 10, p_pos 75.6%. Venues: F1000Research, Gates Open Research, PLOS Computational Biology, PLOS One, eLife. 

### Step-by-Step Writing & Evidence Route

1. Write the proposed mechanism as an observable change under one perturbation. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Define a control exposed to the same handling, timing and measurement effort. Check training information, model capacity and evaluation budget.
3. Measure the intermediate response and test a competing explanation that predicts a different response. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.
4. Move from the control contrast to the intermediate and then the downstream outcome, with uncertainty at each link. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. Specify the condition in which the competing mechanism remains plausible. Check the measurement against an independently acquired reference across its operating range.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “isolate a proposed mechanism” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: neural, network, pathway.

### Differentiation vs. sibling routes

CMP-B13 emphasizes document the observed distribution with benchmark evidence (learning, deep). CMP-B08 emphasizes estimate a conditional association with benchmark evidence (learning, machine).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 2, other positive 29, deficient 10. Positive-side observation: No attributable passage matched the extraction rule in this stratum. Deficient-side observation: “(3) Some of the comparisons between receptors and second-order neurons also compare across evolutionarily distant insect species that may not use the same coding principles.” (10.7554/eLife.107228.sa1)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 2; high-cited 1. Top: No attributable passage matched the extraction rule in this stratum. High-cited: No attributable passage matched the extraction rule in this stratum.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference. “(3) Some of the comparisons between receptors and second-order neurons also compare across evolutionarily distant insect species that may not use the same coding principles.” (10.7554/eLife.107228.sa1)
- **cluster** · The measurement may respond to a different quantity or operating condition. Check the measurement against an independently acquired reference across its operating range. “More so, any claim comparing the differences between two measures in males vs. hermaphrodites should be based on a 2X2 (or 3X2) design (e.g., tested using 2-way ANOVA with an interaction term).” (10.7554/eLife.102309.sa2)
- **cluster** · The available description may leave a consequential analytical choice unspecified. Provide input versions, decision rules and one replay that reproduces a reported exhibit. “For example, reference 23 reports in the abstract that "Odorant concentration had no systematic effect on spike counts, indicating that rate cannot encode intensity.” (10.7554/eLife.107228.sa1)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss parameters. Show the admissible range, independent basis for the selected value and sensitivity across the range.

Reject/Incomplete · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

## CMP-B05 · Synthesize a comparable body of evidence · review, systematic, systematic review

### Tactical pattern

2/7 papers give this move their highest design score. The cluster combines evidence synthesis with benchmark. Its common title terms are review, systematic, systematic review.

### Corpus provenance

Parent CompAI-M01. Papers 7, positive 4, deficient 3, p_pos 57.1%. Venues: F1000Research, Wellcome Open Research. 

### Step-by-Step Writing & Evidence Route

1. Define the question, eligible designs and unit of synthesis. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Publish the search window and screening decisions; identify overlapping study populations. Check training information, model capacity and evaluation budget.
3. Harmonize outcomes and distinguish design heterogeneity from sampling variation. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.
4. Show screening flow, study-level evidence and sensitivity to high-influence or high-bias studies. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. Report which populations, settings and outcome definitions the synthesis can support. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “synthesize a comparable body of evidence” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: review, systematic, systematic review.

### Differentiation vs. sibling routes

CMP-B07 emphasizes calibrate an observation against an independent ruler with stratification evidence (using maldi-tof, recommender using). CMP-B12 emphasizes measure a construct through a sampling instrument with benchmark evidence (papillomavirus discovery, papillomavirus).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 0, other positive 4, deficient 3. Positive-side observation: “Findings regarding CT head examinations, including the reduction in image noise, improved Image quality with better lesion detection, and reduced radiation dose with DLIR compared to IR and FBP, are well documented and supported by specific studies.” (10.5256/f1000research.161532.r268959) Deficient-side observation: “So I would suggest that authors should strengthen the literature review and analysis section if the authors include the following citations & compare the results in the article.” (10.5256/f1000research.188735.r436872)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 0; high-cited 1. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference. “So I would suggest that authors should strengthen the literature review and analysis section if the authors include the following citations & compare the results in the article.” (10.5256/f1000research.188735.r436872)
- **cluster** · A competing explanation can produce the observed association. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound. “The paper concludes that emerging computational approaches offer flexibility and adaptability in confounder control but acknowledges that further validation and comparative research are necessary.” (10.5256/f1000research.175391.r368463)
- **cluster** · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion. “The paper highlights interpretability and generalizability issues but does not thoroughly link them to the evidence provided in the reviewed papers.” (10.5256/f1000research.188735.r434558)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss baseline. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

Reject/Incomplete · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

## CMP-B06 · Connect a measured change to costs or incidence · learning, machine learning, machine

### Tactical pattern

9/9 papers give this move their highest design score. The cluster combines valuation with benchmark. Its common title terms are learning, machine learning, machine.

### Corpus provenance

Parent CompAI-M01. Papers 9, positive 8, deficient 1, p_pos 88.9%. Venues: F1000Research, PLOS ONE, PLOS One, eLife. 

### Step-by-Step Writing & Evidence Route

1. Name the decision maker, affected groups, horizon and valuation unit. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Match prices, access assumptions and counterfactual service levels across alternatives. Check training information, model capacity and evaluation budget.
3. Separate physical quantities from unit valuations and propagate uncertainty in each. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.
4. Show quantities, valuation assumptions and the distribution of net effects across groups. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. Locate the break-even assumption and identify who bears the remaining uncertainty. Define the target operationally and show an example where an alternative definition changes the conclusion.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “connect a measured change to costs or incidence” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: learning, machine learning, machine.

### Differentiation vs. sibling routes

CMP-B07 emphasizes calibrate an observation against an independent ruler with stratification evidence (using maldi-tof, recommender using). CMP-B12 emphasizes measure a construct through a sampling instrument with benchmark evidence (papillomavirus discovery, papillomavirus).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 1, other positive 7, deficient 1. Positive-side observation: No attributable passage matched the extraction rule in this stratum. Deficient-side observation: “However, the reliance on odds ratios makes some results difficult to interpret, and the main conclusions would be clearer if the manuscript also employed other, simpler methods, e.g., a simple mean comparison across groups and an appropriate statistical test.” (10.7554/eLife.113169.sa2)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 1; high-cited 0. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference. “However, the reliance on odds ratios makes some results difficult to interpret, and the main conclusions would be clearer if the manuscript also employed other, simpler methods, e.g., a simple mean comparison across groups and an appropriate statistical test.” (10.7554/eLife.113169.sa2)
- **cluster** · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion. “However, the reliance on odds ratios makes some results difficult to interpret, and the main conclusions would be clearer if the manuscript also employed other, simpler methods, e.g., a simple mean comparison across groups and an appropriate statistical test.” (10.7554/eLife.113169.sa2)
- **cluster** · The measurement may respond to a different quantity or operating condition. Check the measurement against an independently acquired reference across its operating range. “That is plausible, but the survey does not measure how preprints by junior authors are actually treated, so it cannot test the claim.” (10.7554/eLife.113169.sa1)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss reproducibility. Provide input versions, decision rules and one replay that reproduces a reported exhibit.

Reject/Incomplete · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

## CMP-B07 · Calibrate an observation against an independent ruler · using maldi-tof, recommender using, dual-branch neural

### Tactical pattern

3/7 papers give this move their highest design score. The cluster combines calibration with stratification. Its common title terms are using maldi-tof, recommender using, dual-branch neural.

### Corpus provenance

Parent CompAI-M01. Papers 7, positive 5, deficient 2, p_pos 71.4%. Venues: F1000Research, Open Research Europe, PLOS Computational Biology, Wellcome Open Research, eLife. 

### Step-by-Step Writing & Evidence Route

1. Name the observable and the latent quantity it stands in for; specify the units on both axes. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Align the two instruments on the same observations and record failures to match. Check training information, model capacity and evaluation budget.
3. Plot paired discrepancies against level and operating conditions. Estimate offset and proportional error separately. Display the contrast with an interval, the effective sample size and variation among independent units.
4. Show the paired plot first, then the correction on held-out units and its effect on the original conclusion. For the supporting comparison, lead with the pooled estimate, display unit-level distributions, then show the interaction with uncertainty.
5. State the reference range and the error beyond which the measurement would change a decision. Define the target operationally and show an example where an alternative definition changes the conclusion.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “calibrate an observation against an independent ruler” and the exhibits can also resolve a contrast across regimes. Check the locked design against these cluster subjects: using maldi-tof, recommender using, dual-branch neural.

### Differentiation vs. sibling routes

CMP-B13 emphasizes document the observed distribution with benchmark evidence (learning, deep). CMP-B12 emphasizes measure a construct through a sampling instrument with benchmark evidence (papillomavirus discovery, papillomavirus).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 0, other positive 5, deficient 2. Positive-side observation: “Given the different types of septin caging that have been described thus far, a single cell, unbiased approach to quantify and characterise septin recruitment at bacteria is important to fully grasp the role and function of caging.” (10.7554/eLife.97495.sa1) Deficient-side observation: “It would be possible to weigh raw "performance" (to be put into perspective, since some criteria are poorly suited to the method and the gold standard remains uncertain) against computational cost/time, depending on the goals of those who would deploy such a pipeline.” (10.21956/openreseurope.26672.r80671)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 0; high-cited 0. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The reported precision may be insufficient for the stated contrast. Display the contrast with an interval, the effective sample size and variation among independent units. “It would be possible to weigh raw "performance" (to be put into perspective, since some criteria are poorly suited to the method and the gold standard remains uncertain) against computational cost/time, depending on the goals of those who would deploy such a pipeline.” (10.21956/openreseurope.26672.r80671)
- **cluster** · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion. “7) Although appropriate, the statistical analysis lacks further interpretation.” (10.21956/wellcomeopenres.17350.r38663)
- **cluster** · The application claim extends past the settings represented in the evidence. Name the tested settings and isolate one transfer comparison before broadening the claim. “I believe the authors missed an important study limitation.” (10.21956/openreseurope.26672.r80670)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss identification. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound.

Reject/Incomplete · The reported precision may be insufficient for the stated contrast. Display the contrast with an interval, the effective sample size and variation among independent units.

## CMP-B08 · Estimate a conditional association · learning, machine, machine learning

### Tactical pattern

42/42 papers give this move their highest design score. The cluster combines association with benchmark. Its common title terms are learning, machine, machine learning.

### Corpus provenance

Parent CompAI-M05. Papers 42, positive 30, deficient 12, p_pos 71.4%. Venues: F1000Research, Open Research Africa, PLOS Computational Biology, PLOS One, Wellcome Open Research, eLife. 

### Step-by-Step Writing & Evidence Route

1. Define the exposure, response, unit of analysis and target association. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Order covariates in time and identify selection or shared causes before adjustment. Check training information, model capacity and evaluation budget.
3. Show how the estimate changes across justified adjustment sets and plausible measurement errors. Define the target operationally and show an example where an alternative definition changes the conclusion.
4. Present the unadjusted distribution, adjusted contrast and a sensitivity or negative-control analysis. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. State the remaining identification limits and how they affect use of the estimate. Check the measurement against an independently acquired reference across its operating range.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “estimate a conditional association” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: learning, machine, machine learning.

### Differentiation vs. sibling routes

CMP-B07 emphasizes calibrate an observation against an independent ruler with stratification evidence (using maldi-tof, recommender using). CMP-B13 emphasizes document the observed distribution with benchmark evidence (learning, deep).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 0, other positive 30, deficient 12. Positive-side observation: “Strengths: The test offers good flexibility for different kinds of dependence (through adjusting \rho) and seems to have good finite sample performance compared to the literature.” (10.7554/eLife.103703.sa2) Deficient-side observation: “However, I am not yet convinced that these analyses establish the authors' stronger interpretation that cognitive states arise through retiming a shared repertoire of intrinsic flows.” (10.7554/eLife.113069.sa3)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 0; high-cited 1. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion. “However, I am not yet convinced that these analyses establish the authors' stronger interpretation that cognitive states arise through retiming a shared repertoire of intrinsic flows.” (10.7554/eLife.113069.sa3)
- **cluster** · The measurement may respond to a different quantity or operating condition. Check the measurement against an independently acquired reference across its operating range. “All stress-induced changes in activity are assessed by using other tasks since it is not trivial to measure changes in activation of specific regions without comparing different conditions of a task.” (10.7554/eLife.102574.sa1)
- **cluster** · The sampling or replication unit may differ from the claimed unit of inference. List independent units, repeat measurements and exclusions. Recompute uncertainty at the sampling unit. “Readers should view the gradient and network results as a replication with a different decomposition.” (10.7554/eLife.113069.sa2)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss baseline. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

Reject/Incomplete · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion.

## CMP-B09 · Compare alternatives on a common task · neural, network, learning

### Tactical pattern

36/36 papers give this move their highest design score. The cluster combines benchmark with prediction. Its common title terms are neural, network, learning.

### Corpus provenance

Parent CompAI-M01. Papers 36, positive 29, deficient 7, p_pos 80.6%. Venues: Copernicus essd, Copernicus gmd, F1000Research, PLOS Computational Biology, PLOS ONE, PLOS One, PLoS ONE, eLife. 

### Step-by-Step Writing & Evidence Route

1. Define the task and the smallest consequential difference between alternatives. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Give each comparator the same data, operating constraints and tuning opportunity. Check training information, model capacity and evaluation budget.
3. Estimate paired differences and separate changes in method from changes in resource budget. Name the tested settings and isolate one transfer comparison before broadening the claim.
4. Show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking. For the supporting comparison, show typical error, the paired improvement and performance on the least represented units.
5. State which alternative the observed margin supports and where the comparison is inconclusive. Define the target operationally and show an example where an alternative definition changes the conclusion.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “compare alternatives on a common task” and the exhibits can also test predictive transfer against an incumbent. Check the locked design against these cluster subjects: neural, network, learning.

### Differentiation vs. sibling routes

CMP-B07 emphasizes calibrate an observation against an independent ruler with stratification evidence (using maldi-tof, recommender using). CMP-B13 emphasizes document the observed distribution with benchmark evidence (learning, deep).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 3, other positive 26, deficient 7. Positive-side observation: “We have reviewed the manuscript to ensure that the number of genes included in each analysis or the specific coverage thresholds used are clearly stated throughout the text.” (10.7554/eLife.100448.sa4) Deficient-side observation: “In addition, the array of identical landmarks is not representative of natural clutter and, because it is visually repetitive, poses unnatural problems for view-based homing algorithms.” (10.7554/eLife.99140.sa1)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 3; high-cited 5. Top: “We have reviewed the manuscript to ensure that the number of genes included in each analysis or the specific coverage thresholds used are clearly stated throughout the text.” (10.7554/eLife.100448.sa4) High-cited: No attributable passage matched the extraction rule in this stratum.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The application claim extends past the settings represented in the evidence. Name the tested settings and isolate one transfer comparison before broadening the claim. “In addition, the array of identical landmarks is not representative of natural clutter and, because it is visually repetitive, poses unnatural problems for view-based homing algorithms.” (10.7554/eLife.99140.sa1)
- **cluster** · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion. “Since the objective of the model is not clear, the results and discussion section cannot be followed.” (10.5194/gmd-2023-62-RC2)
- **cluster** · The available description may leave a consequential analytical choice unspecified. Provide input versions, decision rules and one replay that reproduces a reported exhibit. “The major weakness of the paper is the lack of consideration for the validation against independent data, both in the choice of data sources and then in the machine learning methodology.” (10.5194/essd-2024-138-RC1)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss baseline. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

Reject/Incomplete · The application claim extends past the settings represented in the evidence. Name the tested settings and isolate one transfer comparison before broadening the claim.

## CMP-B10 · Test predictive transfer against an incumbent · machine, machine learning, survey

### Tactical pattern

10/10 papers give this move their highest design score. The cluster combines prediction with survey. Its common title terms are machine, machine learning, survey.

### Corpus provenance

Parent CompAI-M01. Papers 10, positive 7, deficient 3, p_pos 70.0%. Venues: F1000Research, Gates Open Research, PLOS ONE, PLOS One. 

### Step-by-Step Writing & Evidence Route

1. Specify the prediction target, horizon and information available at use time. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Choose an incumbent that has the same inputs, tuning access and prediction horizon. Check training information, model capacity and evaluation budget.
3. Hold out entire deployment units and fit all preprocessing on the training partition. Define the target operationally and show an example where an alternative definition changes the conclusion.
4. Show typical error, the paired improvement and performance on the least represented units. For the supporting comparison, show response flow, item distributions and group contrasts with sample sizes.
5. Report failure conditions and the minimum improvement required for the proposed use. Check the measurement against an independently acquired reference across its operating range.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “test predictive transfer against an incumbent” and the exhibits can also measure a construct through a sampling instrument. Check the locked design against these cluster subjects: machine, machine learning, survey.

### Differentiation vs. sibling routes

CMP-B12 emphasizes measure a construct through a sampling instrument with benchmark evidence (papillomavirus discovery, papillomavirus). CMP-B07 emphasizes calibrate an observation against an independent ruler with stratification evidence (using maldi-tof, recommender using).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 1, other positive 6, deficient 3. Positive-side observation: No attributable passage matched the extraction rule in this stratum. Deficient-side observation: “However, several issues concerning conceptual framing/scope, methodology, and interpretation must be addressed to improve the rigor and presentation of this paper.” (10.5256/f1000research.171606.r415900)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 1; high-cited 2. Top: No attributable passage matched the extraction rule in this stratum. High-cited: “Its objectives are articulated, and the findings are well presented, aligning with broader discussions on digital education and technology integration.” (10.5256/f1000research.177692.r373182)

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion. “However, several issues concerning conceptual framing/scope, methodology, and interpretation must be addressed to improve the rigor and presentation of this paper.” (10.5256/f1000research.171606.r415900)
- **cluster** · The measurement may respond to a different quantity or operating condition. Check the measurement against an independently acquired reference across its operating range. “The paper needs some justifications for these concerns: The reason why they only applied 1 Machine learning algorithm (ANN), while their previous research (11) applied 6 algorithms?The reason why they chose kNN for data imputation and SMOTE for data balancingReconsider differentiating validation and testing data.Feature importance is done before or after learning model developmentFigure 1 is not systematic and clearIt will be interesting if they also compare the accuracy with and without SMOTEThey must explain why ANN doesn't perform better than Random forest, SVM, extreme gradient boosting, and gradient boosting in the discussion.” (10.5256/f1000research.154905.r274788)
- **cluster** · The available description may leave a consequential analytical choice unspecified. Provide input versions, decision rules and one replay that reproduces a reported exhibit. “Using PMA-Ethiopia data is appropriate, but the paper omits crucial methodological details that affect validity and reproducibility: Sampling methodology: While the study mentions weighting, it does not sufficiently explain the PMA survey design and whether stratification or clustering were incorporated and accounted for.” (10.5256/f1000research.171606.r415900)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss definition. Define the target operationally and show an example where an alternative definition changes the conclusion.

Reject/Incomplete · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion.

## CMP-B11 · Trace a result across spatial supports · spatial, high-resolution, learning

### Tactical pattern

25/25 papers give this move their highest design score. The cluster combines spatial scale with association. Its common title terms are spatial, high-resolution, learning.

### Corpus provenance

Parent CompAI-M06. Papers 25, positive 12, deficient 13, p_pos 48.0%. Venues: Copernicus egusphere, Copernicus essd, F1000Research, Open Research Europe, PLOS Computational Biology, PLOS One, PLoS ONE, eLife. 

### Step-by-Step Writing & Evidence Route

1. Define the support of each observation and the target area of inference. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Hold footprint, period and observation effort fixed across spatial grains. Check training information, model capacity and evaluation budget.
3. Compare within-unit variation with between-unit variation and examine spatial dependence. Show the admissible range, independent basis for the selected value and sensitivity across the range.
4. Sequence the native-support map, common-support contrast and geographically held-out errors. For the supporting comparison, present the unadjusted distribution, adjusted contrast and a sensitivity or negative-control analysis.
5. Report the coarsest tested support that preserves the conclusion and the unsampled area. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “trace a result across spatial supports” and the exhibits can also estimate a conditional association. Check the locked design against these cluster subjects: spatial, high-resolution, learning.

### Differentiation vs. sibling routes

CMP-B15 emphasizes test predictive transfer against an incumbent with benchmark evidence (prediction, learning). CMP-B09 emphasizes compare alternatives on a common task with prediction evidence (neural, network).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 1, other positive 11, deficient 13. Positive-side observation: “The workflow of the geoprocessing is well described and includes a good error estimation section, which increases the robustness of the results.” (10.1371/journal.pone.0229448.r001) Deficient-side observation: “(3) Lack of clarity around assumptions Several assumptions and analyses (e.g., symmetry breaking, linearity, stability conditions) are introduced without justification or overstated.” (10.7554/eLife.107224.sa2)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 1; high-cited 1. Top: “The workflow of the geoprocessing is well described and includes a good error estimation section, which increases the robustness of the results.” (10.1371/journal.pone.0229448.r001) High-cited: No attributable passage matched the extraction rule in this stratum.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · A parameter or threshold choice may determine the reported result. Show the admissible range, independent basis for the selected value and sensitivity across the range. “(3) Lack of clarity around assumptions Several assumptions and analyses (e.g., symmetry breaking, linearity, stability conditions) are introduced without justification or overstated.” (10.7554/eLife.107224.sa2)
- **cluster** · A competing explanation can produce the observed association. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound. “Implementing such an approach, or at least comparing it with the current modelling strategy, could yield more reliable and potentially less biased estimates of multiple pRFs, particularly in white matter where signal quality is limited.” (10.7554/eLife.110399.sa1)
- **cluster** · The measurement may respond to a different quantity or operating condition. Check the measurement against an independently acquired reference across its operating range. “The manuscript should include a detailed sensitivity analysis to highlight the impact of different parameters on the GEST model's accuracy and reliability.” (10.5194/essd-2024-190-RC1)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss reproducibility. Provide input versions, decision rules and one replay that reproduces a reported exhibit.

Reject/Incomplete · A parameter or threshold choice may determine the reported result. Show the admissible range, independent basis for the selected value and sensitivity across the range.

## CMP-B12 · Measure a construct through a sampling instrument · papillomavirus discovery, papillomavirus, petabase-scale

### Tactical pattern

4/11 papers give this move their highest design score. The cluster combines survey with benchmark. Its common title terms are papillomavirus discovery, papillomavirus, petabase-scale.

### Corpus provenance

Parent CompAI-M01. Papers 11, positive 7, deficient 4, p_pos 63.6%. Venues: F1000Research, Gates Open Research, PLOS One, Wellcome Open Research, eLife. 

### Step-by-Step Writing & Evidence Route

1. Define the construct, respondent population and recall window. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Describe recruitment and item wording; identify who could not answer each item. Check training information, model capacity and evaluation budget.
3. Test construct validity or coding agreement and examine a plausible alternative interpretation. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.
4. Show response flow, item distributions and group contrasts with sample sizes. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. Bound inference to the recruitment frame and explain how nonresponse could change the conclusion. List independent units, repeat measurements and exclusions. Recompute uncertainty at the sampling unit.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “measure a construct through a sampling instrument” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: papillomavirus discovery, papillomavirus, petabase-scale.

### Differentiation vs. sibling routes

CMP-B10 emphasizes test predictive transfer against an incumbent with survey evidence (machine, machine learning). CMP-B13 emphasizes document the observed distribution with benchmark evidence (learning, deep).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 0, other positive 7, deficient 4. Positive-side observation: “Statistical analysis: The tests used for comparing the image quality measures and interobserver agreement appear appropriate.” (10.5256/f1000research.165371.r296706) Deficient-side observation: “I suggest you should add specific details about these analyses (e.g., what age groups and regions were compared, what alternative combinations of data inputs and predicted outcomes were used) and summarize the findings in the results section.” (10.21956/gatesopenres.16324.r36854)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 0; high-cited 1. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference. “I suggest you should add specific details about these analyses (e.g., what age groups and regions were compared, what alternative combinations of data inputs and predicted outcomes were used) and summarize the findings in the results section.” (10.21956/gatesopenres.16324.r36854)
- **cluster** · The sampling or replication unit may differ from the claimed unit of inference. List independent units, repeat measurements and exclusions. Recompute uncertainty at the sampling unit. “Third, although the Methods section mentions systematic searching, qualitative content analysis, open, axial, and selective coding, triangulation, and the use of NVivo 14, it still lacks sufficient detail to allow rigorous replication of the study.” (10.5256/f1000research.189547.r468735)
- **cluster** · A competing explanation can produce the observed association. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound. “More concrete examples of how the insights could inform health policy, public health strategies, or electoral decision-making would strengthen the paper's impact.The use of Google Translate for data translation could introduce biases.” (10.21956/wellcomeopenres.20483.r115207)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss baseline. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

Reject/Incomplete · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

## CMP-B13 · Document the observed distribution · learning, deep, statistics

### Tactical pattern

30/30 papers give this move their highest design score. The cluster combines inventory with benchmark. Its common title terms are learning, deep, statistics.

### Corpus provenance

Parent CompAI-M01. Papers 30, positive 25, deficient 5, p_pos 83.3%. Venues: Copernicus egusphere, F1000Research, PLOS Computational Biology, PLOS One, eLife. 

### Step-by-Step Writing & Evidence Route

1. Specify the population, observation unit and occurrence criterion. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Document search effort, eligibility and repeated observations of the same unit. Check training information, model capacity and evaluation budget.
3. Estimate the distribution with detection limits and sampling uncertainty. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.
4. Show effort and observations together before comparing strata or sites. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. Name the unobserved part of the frame and what further sampling would resolve. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “document the observed distribution” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: learning, deep, statistics.

### Differentiation vs. sibling routes

CMP-B12 emphasizes measure a construct through a sampling instrument with benchmark evidence (papillomavirus discovery, papillomavirus). CMP-B07 emphasizes calibrate an observation against an independent ruler with stratification evidence (using maldi-tof, recommender using).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 0, other positive 25, deficient 5. Positive-side observation: “Resource accessibility (ColonyExplorer portal, code, trained models) is excellent, allowing future integration of different genetic backgrounds and environmental contexts.” (10.7554/eLife.112157.sa2) Deficient-side observation: “For instance, have you considered comparing your results with independent data not used in your scheme, such as MCS reflection studies that constrain the thickness of shallow sedimentary layers?” (10.5194/egusphere-2024-684-RC1)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 0; high-cited 1. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference. “For instance, have you considered comparing your results with independent data not used in your scheme, such as MCS reflection studies that constrain the thickness of shallow sedimentary layers?” (10.5194/egusphere-2024-684-RC1)
- **cluster** · A competing explanation can produce the observed association. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound. “The additional analyses do not convincingly demonstrate that these two extremely different simulation datasets (1500 microsecond unbiased MD for a-synuclein + fasudil, 23 separate 1-4 microsecond simulations of apo a-synuclein) are directly comparable for the purposes of building MSMs.” (10.7554/eLife.97709.sa2)
- **cluster** · The measurement may respond to a different quantity or operating condition. Check the measurement against an independently acquired reference across its operating range. “If an experimental binding affinity and the effect on alpha-synuclein aggregation have been measured, they should be reported.” (10.7554/eLife.97709.sa4)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss reproducibility. Provide input versions, decision rules and one replay that reproduces a reported exhibit.

Reject/Incomplete · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

## CMP-B14 · Locate a change against a temporal baseline · trends, sub, neural

### Tactical pattern

11/11 papers give this move their highest design score. The cluster combines temporal change with association. Its common title terms are trends, sub, neural.

### Corpus provenance

Parent CompAI-M01. Papers 11, positive 5, deficient 6, p_pos 45.5%. Venues: Copernicus egusphere, Copernicus essd, F1000Research, PLOS Biology, PLOS Computational Biology, eLife. 

### Step-by-Step Writing & Evidence Route

1. Specify the event, time origin and observation window used to measure change. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Check trends, seasonality and changes of instrument or eligibility before the focal event. Check training information, model capacity and evaluation budget.
3. Estimate change on matched observation windows and test an alternative event date or temporal model. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.
4. Show the raw trajectory before the adjusted change and its stability across windows. For the supporting comparison, present the unadjusted distribution, adjusted contrast and a sensitivity or negative-control analysis.
5. State the supported duration and which concurrent changes limit attribution. Define the target operationally and show an example where an alternative definition changes the conclusion.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “locate a change against a temporal baseline” and the exhibits can also estimate a conditional association. Check the locked design against these cluster subjects: trends, sub, neural.

### Differentiation vs. sibling routes

CMP-B09 emphasizes compare alternatives on a common task with prediction evidence (neural, network). CMP-B13 emphasizes document the observed distribution with benchmark evidence (learning, deep).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 0, other positive 5, deficient 6. Positive-side observation: “Reviewer #2 (Public review): Summary: Methods to infer action potentials from fluorescence-based measurements of intracellular calcium dynamics are important for optical measurements of activity across large populations of neurons.” (10.7554/eLife.94723.sa2) Deficient-side observation: “The methods identify how the rate of ocean absorption has changes and how each of the methods that are also compared (within the inter-comparison) does or does not capture similar trends.” (10.5194/essd-2022-71-RC4)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 0; high-cited 2. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference. “The methods identify how the rate of ocean absorption has changes and how each of the methods that are also compared (within the inter-comparison) does or does not capture similar trends.” (10.5194/essd-2022-71-RC4)
- **cluster** · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion. “The authors suggest that because cross-list SP1 similarity is found in recalled items that this supports the boundary interpretation.” (10.7554/eLife.90576.sa2)
- **cluster** · A competing explanation can produce the observed association. Order exposure and covariates in time and report an isolating control or explicit sensitivity bound. “❌ Data Extraction & Preprocessing: The paper does not discuss potential data biases (e.g., missing articles due to indexing limitations).” (10.5256/f1000research.178111.r368692)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss measurement. Check the measurement against an independently acquired reference across its operating range.

Reject/Incomplete · The comparison may change multiple conditions at once. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

## CMP-B15 · Test predictive transfer against an incumbent · prediction, learning, machine learning

### Tactical pattern

20/20 papers give this move their highest design score. The cluster combines prediction with benchmark. Its common title terms are prediction, learning, machine learning.

### Corpus provenance

Parent CompAI-M03. Papers 20, positive 14, deficient 6, p_pos 70.0%. Venues: Copernicus acp, Copernicus egusphere, F1000Research, PLOS Computational Biology, PLOS One, Wellcome Open Research, eLife. 

### Step-by-Step Writing & Evidence Route

1. Specify the prediction target, horizon and information available at use time. Define the relevant unit (dataset, task or user) for the prediction, measurement or interaction outcome.
2. Choose an incumbent that has the same inputs, tuning access and prediction horizon. Check training information, model capacity and evaluation budget.
3. Hold out entire deployment units and fit all preprocessing on the training partition. Reserve independent units, document preprocessing boundaries and compare with an external observation.
4. Show typical error, the paired improvement and performance on the least represented units. For the supporting comparison, show per-unit contrasts, uncertainty and the hardest operating condition before the average ranking.
5. Report failure conditions and the minimum improvement required for the proposed use. Define the target operationally and show an example where an alternative definition changes the conclusion.

### Selection Basis · When to pick this route

Choose this route when the ledger supports “test predictive transfer against an incumbent” and the exhibits can also compare alternatives on a common task. Check the locked design against these cluster subjects: prediction, learning, machine learning.

### Differentiation vs. sibling routes

CMP-B03 emphasizes test predictive transfer against an incumbent with benchmark evidence (learning, machine). CMP-B10 emphasizes test predictive transfer against an incumbent with survey evidence (machine, machine learning).

### Top-Tier vs. Deficient/Reject Gap

Top-tier 0, other positive 14, deficient 6. Positive-side observation: “The in silico design is comprehensive and adequate for the proposed comparisons.” (10.7554/eLife.97821.sa2) Deficient-side observation: “The manuscript mentions cross-validation in the fitness function but does not specify: Number of folds Temporal cross-validation strategy (rolling origin?) Random seed control” (10.5256/f1000research.189816.r459339)

### Top-Tier vs. High-Cited Substrate Gap

Top-tier 0; high-cited 1. A within-cluster comparison requires observations in both tiers.

### Referee Risk Matrix & Tactical Failure Modes

- **cluster** · The validation may reuse information from model construction. Reserve independent units, document preprocessing boundaries and compare with an external observation. “The manuscript mentions cross-validation in the fitness function but does not specify: Number of folds Temporal cross-validation strategy (rolling origin?) Random seed control” (10.5256/f1000research.189816.r459339)
- **cluster** · The target or its interpretation may be ambiguous. Define the target operationally and show an example where an alternative definition changes the conclusion. “The conclusion should clearly restate how the results align with the stated objectives, explicitly acknowledge limitations, and outline concrete directions for future research.” (10.5256/f1000research.190231.r460209)
- **cluster** · A parameter or threshold choice may determine the reported result. Show the admissible range, independent basis for the selected value and sensitivity across the range. “NN4CAST as applied here is not capable of tackling these kinds of problems: for models with many deep layers and large numbers of parameters because training will become impractically slow without GPU support.” (10.5194/egusphere-2024-2897-RC3)

### Paper-Agnostic Empirical Lessons

Top/Accept · Positive reports in this cluster discuss baseline. Use the same inputs and units for each comparator. Report the paired contrast and every remaining difference.

Reject/Incomplete · The validation may reuse information from model construction. Reserve independent units, document preprocessing boundaries and compare with an external observation.

## CMP-C00 · Reframe As Solvable Object · C00

### Tactical pattern

This cluster recasts an opaque transparency question about an already-trained model or dataset — which feature/datum/internal component is responsible, how uncertain a prediction is, what a hidden representation encodes — as a concrete measurement over a well-studied object: a manifold-constrained counterfactual optimization, a submodular subset selection, an expectation/estimator over marginal statistics, an additive decomposition into a (often sparse) basis, or an influence/Shapley score accumulated along the optimization trajectory. The decisive move is choosing the right unit of analysis and the right faithfulness constraint so the resulting scores reflect the model's actual computation rather than an off-distribution or post-hoc artifact — e.g., searching counterfactuals only on the learned data manifold, decomposing into monosemantic sparse directions before causal tracing, or embedding the explanatory predictors as the primary decision representation. Tractability is then bought with a single compression trick (random projection, greedy submodular search, fixed-size accumulator vectors, closed-form per-step expansion). Fidelity is finally certified either by a causal intervention that flips model behavior when the identified object is perturbed, or by a soundness/optimality proof, rather than by the visual plausibility of the produced explanation.

### Corpus provenance

Parent reframe_as_solvable_object. Papers 46, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Pin down the opaque target as a precise quantity. Take the informal question — why did it decide this, how much did this datum matter, how confident should it be — and commit to a formal definition of responsibility or uncertainty rather than leaving it implicit. A definition you cannot defend as the 'real' quantity (no soundness argument, no axiomatic grounding) is the first thing reviewers attack, so make the definition itself a load-bearing claim, not a notational convenience.
2. Map the quantity onto an existing well-understood object and its solver. Recognize the target as an instance of counterfactual optimization, subset selection, expectation estimation, basis decomposition, or influence/Shapley allocation so that mature machinery and guarantees apply. Choose the object whose native correctness criterion already coincides with what 'faithful' means for your quantity, rather than the one that is merely most familiar.
3. Fix the unit of analysis and the faithfulness constraint before computing anything. Decide whether the atoms are raw inputs, grouped regions, native architectural components, or a learned sparse basis, and impose the constraint that keeps every output on the model's own manifold or consistent with its computation. Skipping this — pointing an off-the-shelf tool at a coarser granularity or a new architecture without re-justifying that the signal survives the move — is the canonical mechanical-wrapper rejection.
4. Buy tractability with one compression or linearization trick. Convert the exact-but-expensive object (exponential subset re-evaluation, full-parameter kernels, trajectory re-simulation) into something computable via random projection, greedy submodular search, fixed-size accumulators, or local per-step expansion. The trick must provably preserve the ranking or value it approximates; a fast approximation that silently changes the quantity is no better than the heuristic it replaces.
5. Certify fidelity causally or by proof, not by plausibility. Validate that perturbing or ablating the identified object actually shifts model behavior in the predicted direction, or prove the estimator is unbiased, optimal, or sound under stated conditions. Correlational evidence, eyeballed heatmaps, or 'looks reasonable' without a confound-controlling test is precisely the gap that sinks otherwise-clever reframings.

### Selection Basis · When to pick this route

Pick this instantiation when the problem is to explain, attribute, or quantify confidence about a single already-trained model or fixed dataset and you need a faithful per-unit responsibility or uncertainty score — not when the structure is competitive/multi-party (which favors an equilibrium reframe) or generative across successive populations. The tell is a fixed artifact whose internal behavior you must measure, plus an existing measurement object (counterfactual, subset selection, decomposition, influence/Shapley, causal mediation) you can validate by perturbing the model itself.

### Differentiation vs. sibling routes

Where sibling cluster 27 reframes its target as a differentiable multi-agent game whose Nash equilibrium is engineered to coincide with the desired solution — making equilibrium existence/coincidence the correctness criterion — this cluster reframes opaque model-transparency questions as a measurement: an estimator, selector, or decomposition whose output is a per-unit responsibility or uncertainty score and whose correctness criterion is fidelity-to-a-fixed-model, certified by causal intervention or a soundness proof. Sibling cluster 21 instead reframes its problem as a generative iterated-transmission / emergent-language process — a dynamics over successive learner generations rather than a static scoring of one trained artifact. The distinguishing move here is that the object being solved produces an attribution or uncertainty number about an already-trained model or dataset and is validated by perturbing that model, not by reaching an equilibrium (cluster 27) or simulating a transmission dynamic (cluster 21).

### Top-Tier vs. Deficient/Reject Gap

The decisive, observable difference is whether a correspondence is proven and whether the new object actually unlocks something. Accepted work pairs the reframe with a load-bearing theorem — the game's equilibrium recovers the ordered components, a near-stationary point extends to a full-problem equilibrium, the objective is submodular so greedy is near-optimal, corrected data provably lowers held-out error versus removal — and then shows the object imports machinery the native formulation blocked: decentralized updates, closed-form attribution computable from a few snapshots, sequence-model scaling, or value-estimator-free supervision. Rejected work typically stops at the reformulation: it wraps an off-the-shelf solver (a variance decomposition, a Shapley estimator, a linear program) around a new input granularity or domain, leaves the reason the object's solution is 'correct' at the level of intuition (an equal-credit split, a frequency definition), or never formally defines the object being solved (an undefined deceptive action, an unspecified threat model). A second concrete tell: accepted reframings delete a previously-mandatory component (an estimator, a retraining loop, a centralized normalization) and verify the promised tractability at the claimed scale, whereas rejected ones add machinery and leave scalability or a load-bearing assumption (an exact algebraic relationship) unexamined.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample is small (five papers) and skewed toward one sub-family — extracting a structured object from a trained system (a computational circuit, a portable task vector, a covariance-eigenvalue reliability score, sparse interpretable latent dimensions) and validating it causally. These papers succeed by demonstrating that the object exists and causally drives behavior, but they remain largely phenomenological: the object is found and probed, not derived from a principle, and they carry no correspondence guarantee or optimality result — several are explicitly noted as showing 'that' the object exists without explaining 'how' or 'why' it must. Oral papers in the same territory go a step further: they derive the reframing from first principles, state the structural condition under which the mapping is valid, and show the reframed object enables a new capability or a provable improvement rather than a measurement. Put plainly, an HC paper convincingly answers 'this object exists and matters'; an Oral paper additionally answers 'here is why solving this object is equivalent to solving the original, and here is what that equivalence buys you.'

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Pointing an off-the-shelf decomposition at a coarser input granularity without showing the coarser units preserve the signal reads as a wrapper, not a contribution. Map the quantity onto an existing well-understood object and its solver. Recognize the target as an instance of counterfactual optimization, subset selection, expectation estimation, basis decomposition, or influence/Shapley allocation so that mature machinery and guarantees apply. Choose the object whose native correctness criterion already coincides with what 'faithful' means for your quantity, rather than the one that is merely most familiar. 
- **Microsoft card synthesis** · Porting a known attribution technique to a new architecture or domain while ignoring that technique's documented failure modes — and omitting comparisons to alternatives — leaves reviewers unable to see any unique benefit. Fix the unit of analysis and the faithfulness constraint before computing anything. Decide whether the atoms are raw inputs, grouped regions, native architectural components, or a learned sparse basis, and impose the constraint that keeps every output on the model's own manifold or consistent with its computation. Skipping this — pointing an off-the-shelf tool at a coarser granularity or a new architecture without re-justifying that the signal survives the move — is the canonical mechanical-wrapper rejection. 
- **Microsoft card synthesis** · Proposing a new attribution definition without an axiomatic or causal argument for why it should count as ground-truth collapses the moment a reviewer asks why this is the real importance. Buy tractability with one compression or linearization trick. Convert the exact-but-expensive object (exponential subset re-evaluation, full-parameter kernels, trajectory re-simulation) into something computable via random projection, greedy submodular search, fixed-size accumulators, or local per-step expansion. The trick must provably preserve the ranking or value it approximates; a fast approximation that silently changes the quantity is no better than the heuristic it replaces. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Embedding the explanatory quantities as the primary basis of the model's decision — rather than fitting them as a separate post-hoc proxy — makes an explanation sound by construction, even when it introduces a circular dependency you must resolve with lagged targets. - Constraining a counterfactual search or decomposition to the model's own learned geometry (a generative manifold, a residual-additive subspace, a shared cross-modal space) keeps the reframed object faithful instead of producing off-distribution artifacts.

Reject/Incomplete · - Pointing an off-the-shelf decomposition at a coarser input granularity without showing the coarser units preserve the signal reads as a wrapper, not a contribution. - Porting a known attribution technique to a new architecture or domain while ignoring that technique's documented failure modes — and omitting comparisons to alternatives — leaves reviewers unable to see any unique benefit.

## CMP-C01 · Assumption Audit And Pivot · C01

### Tactical pattern

Audit the assumption that a successful test in a controlled setting establishes readiness in the intended setting.

### Corpus provenance

Parent assumption_audit_and_pivot. Papers 48, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Name the deployment assumption and the observable endpoint.
2. Describe the conditions available during evaluation and intended use.
3. Isolate the discrepant condition in a paired, benign test.
4. Show the original result, matched result and uncertainty under a second setting.
5. Limit conclusions to the measured conditions and identify an independent validation.

### Selection Basis · When to pick this route

Choose when an independently documented setting violates a specific evaluation assumption and a matched comparison quantifies the change.

### Differentiation vs. sibling routes

Other assumption audits emphasize the estimator or representation. This route checks whether the evaluation conditions represent intended use.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions perform three observable moves that rejected ones skip. First, after naming the assumption they verify the pivoted condition concretely — measuring that the weaker condition holds in real or natural data, or that the violated property is reachable by a bounded adversary — whereas rejected papers relax an assumption and immediately substitute an equally strong or unverifiable one (a linear-Gaussian form, an abstract regularity condition with no exhibited satisfying function class). Second, accepted relaxations ship a tightness certificate — a matching lower bound, an exact algebraic equivalence, or an impossibility result — while rejected ones offer only a one-directional upper bound or a bare empirical demonstration, leaving open whether the pivot was the real barrier or just loose analysis. Third, accepted papers establish that prior methods fail precisely because of the audited assumption via an explicit counterexample or failure-case characterization, and for exploits they trace success to a structural pipeline mechanism that becomes a reusable template; rejected papers instead present the work as a generalization or an isolated trick, bundle off-the-shelf components without isolating the load-bearing pivot, or never exercise the theoretical tool they claim as their contribution.

### Top-Tier vs. High-Cited Substrate Gap

With a moderate HC sample (~10 papers, several of them attacks, benchmarks, or scaling studies), the pattern is that HC papers pivot on an assumption and characterize the consequence at scale or package it as urgently needed reusable infrastructure — a power-law fit for an attack, a measured safety/helpfulness trade-off, a large boundary-targeting benchmark, a broadly transferable defense — but typically stop at empirical characterization or a single bound. Oral papers add a tightness certificate on top of the same pivot: a matching lower bound, an exact equivalence, an identifiability proof, or an impossibility/optimality result that converts 'this works and here is how well' into 'this is provably the right lever and here is the exact boundary.' Oral papers also more often formalize the failure modes of prior approaches before presenting the positive result, so the pivot reads as a principled diagnosis rather than a strong empirical finding. Given the sample size this is a tendency rather than a strict law.

### Referee Risk Matrix & Tactical Failure Modes

- **editorial adaptation** · A change of setting confounds the comparison. Keep the evaluation units and observables fixed. 

### Paper-Agnostic Empirical Lessons

Top/Accept · Document the discrepancy and demonstrate a matched correction.

Reject/Incomplete · An untested setting change leaves attribution ambiguous.

## CMP-C02 · Controlled Diagnostic Design · C02

### Tactical pattern

The shared move is to construct a controlled set of evaluation instances in which exactly one named confound is either structurally blocked or independently varied, then report the divergence between apparent and de-confounded performance as the primary result rather than an aggregate leaderboard score. Concretely the authors do one of: parameterize instances as templates with typed slots and consistency constraints so surface form varies independently of reasoning structure; generate instances from a formal specification so intermediate steps are verifiable; gate instances by provenance timestamp relative to each system's training cutoff; stratify instances by realism (pedagogical versus production); suppress one input cue or withhold one modality at a time; randomize answer-option order; or build same-source positive/negative pairs with controlled defect injection. The confounds attacked are recurring and specific — memorization/contamination, surface style, the generating source's capability, single-modality shortcuts, scoring-function nonlinearity, and task-format exposure — and the load-bearing artifact is always the controlled instance set paired with an oracle independent of the system under test. The headline finding is the measured gap itself (a transition that vanishes under a linear metric, a score that collapses when an irrelevant clause is inserted, an 87%-versus-37% split between pedagogical and production partitions), used to overturn a face-value reading of an existing measurement.

### Corpus provenance

Parent controlled_diagnostic_design. Papers 86, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Name the exact confound and the true property it masks. Write down the single manipulable artifact you believe is inflating the current measurement — a memorized test set, a surface-style cue, the generating source's capability, a single-modality shortcut, a nonlinear scoring function, or task-format exposure — and state precisely which property it is being mistaken for. A diffuse 'this benchmark is flawed' framing is insufficient; instruments whose target confound is never pinned to one variable are turned away as vague.
2. Construct controlled instances that block or independently vary that one confound while holding everything else fixed. Use synthetic generation from a formal spec, typed-slot templates with consistency constraints, per-cue suppression, provenance/timestamp gating, realism stratification, or matched same-source pairs with injected defects — whatever isolates the chosen axis. Keep all other axes constant so any measured difference is attributable to the confound alone; uncontrolled co-variation between surface change and structural change is the most common reason the isolation claim fails.
3. Supply ground truth that is independent of the system under evaluation. Verifiability must come from how the instance was constructed — a known derivation path, a planted failure region, a mechanistic pass/fail criterion, an exchangeability-based null distribution — never from the evaluand's own consensus or a self-asserted, contested definition. Designs whose oracle is the very population being judged, or that hardcode the definition they claim to test, are rejected for circularity.
4. Report the divergence between apparent and de-confounded performance as the headline result, and ensure it reveals something not knowable in advance. The contribution is the gap itself — a discontinuity that disappears, a score that drops sharply, a partition that splits cleanly — not a restatement of a limitation the field already accepted. An instrument that merely re-confirms a documented shortcut, surfacing no previously unmeasurable failure, reads as confirmatory and is declined.
5. Bound the claim to exactly what the instances probe and demonstrate the isolated signal survives outside the controlled regime. Show transfer from synthetic to realistic conditions, or explicitly scope the conclusion to the task structure actually tested. A narrow single-task or small-N instrument carrying broad capability claims invites a scope-mismatch rejection, and a synthetic-only result with no real-world corroboration invites an ecological-validity rejection.

### Selection Basis · When to pick this route

Reach for this when you can name a specific shortcut or artifact you suspect is inflating a reported measurement AND you can construct instances that hold it fixed or vary it independently while an oracle independent of the system under test scores the de-confounded instances. If you cannot block the confound without retreating to an artificial regime, or your only available ground truth is the evaluand itself, this tactic will collapse into circularity.

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions isolate the confound with a construction where exactly one axis moves — same-source contrastive pairs, permuted-versus-canonical presentations, real-to-synthetic ablations holding all else fixed — and then back the claim with a trivial/non-adaptive baseline, an external anchor (human norms, exchangeability, mechanistic verification), and a causal control that explicitly rules out surface similarity, quality, or entropy-proximity. Rejected executions assert the confound's effect rather than isolating it: they leave alternative explanations uncontrolled, validate against ground truth derived from the same biased instrument (circularity), or compare without trivial and compute-matched baselines so configuration artifacts masquerade as findings. Accepted work reports the divergence itself as the result (e.g., a gap between two partitions or two scoring functions that collapses or persists under intervention); rejected work reports a single number whose attribution is ambiguous. Accepted work ties the controlled instrument to a realistic deployment condition and converts the finding into a correction, threat model, or protocol; rejected work stops at a contrived construction or a heuristic patch. The difference is not how surprising the conclusion sounds but whether the design structurally forecloses the artifact-based explanation.

### Top-Tier vs. High-Cited Substrate Gap

With a reasonably sized HC sample (roughly a dozen distinct high-cited, non-oral papers), the pattern is clear: HC papers earn their citations by filling a void with broad, reusable measurement infrastructure — multi-domain coverage, realistic environments, scalable proxy pipelines, or live preference platforms — that the community adopts as a shared evaluation substrate. They are valued for breadth, reproducibility, and being first to a needed resource, and their reviews often note that the headline result is unsurprising or that analysis depth is thin. Oral papers add a single decisive isolating move on top of solid construction: they take an existing, widely trusted measurement and show, through a controlled intervention, that a believed property is partly or wholly a measurement artifact — a discontinuity that lives in the scoring function, an alignment that is really positional bias, a capability gap that is really differential task exposure. The graduating ingredient is a sharp reattribution backed by a formal argument, an exact null, or a causal control, which reframes how the community should interpret a whole class of prior results rather than merely supplying more or broader data.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A diagnostic that only re-confirms a shortcut already known in advance, surfacing no previously unmeasurable failure, is read as confirmatory rather than as a contribution. Construct controlled instances that block or independently vary that one confound while holding everything else fixed. Use synthetic generation from a formal spec, typed-slot templates with consistency constraints, per-cue suppression, provenance/timestamp gating, realism stratification, or matched same-source pairs with injected defects — whatever isolates the chosen axis. Keep all other axes constant so any measured difference is attributable to the confound alone; uncontrolled co-variation between surface change and structural change is the most common reason the isolation claim fails. 
- **Microsoft card synthesis** · Validating a synthetic-ground-truth instrument only on synthetic data, without demonstrating that the controlled finding transfers to real-world instances, leaves ecological validity unestablished and undermines the central claim. Supply ground truth that is independent of the system under evaluation. Verifiability must come from how the instance was constructed — a known derivation path, a planted failure region, a mechanistic pass/fail criterion, an exchangeability-based null distribution — never from the evaluand's own consensus or a self-asserted, contested definition. Designs whose oracle is the very population being judged, or that hardcode the definition they claim to test, are rejected for circularity. 
- **Microsoft card synthesis** · Building the instrument around one contested definition of the target property means it cannot independently confirm that the definition is correct, and reviewers flag the resulting circularity. Report the divergence between apparent and de-confounded performance as the headline result, and ensure it reveals something not knowable in advance. The contribution is the gap itself — a discontinuity that disappears, a score that drops sharply, a partition that splits cleanly — not a restatement of a limitation the field already accepted. An instrument that merely re-confirms a documented shortcut, surfacing no previously unmeasurable failure, reads as confirmatory and is declined. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Treat the scoring function as an active independent variable: swapping a nonlinear metric for a continuous one on the same fixed outputs can dissolve an apparent capability discontinuity, proving it was a measurement artifact rather than a real jump. - When systems differ in their exposure to a confound, equalize by applying the confounding treatment uniformly to all of them rather than trying to strip it out of the advantaged ones.

Reject/Incomplete · - A diagnostic that only re-confirms a shortcut already known in advance, surfacing no previously unmeasurable failure, is read as confirmatory rather than as a contribution. - Validating a synthetic-ground-truth instrument only on synthetic data, without demonstrating that the controlled finding transfers to real-world instances, leaves ecological validity unestablished and undermines the central claim.

## CMP-C03 · Adapt Via Conditioning · C03

### Tactical pattern

Express a whole family of heterogeneous target tasks in one canonical conditioning schema — an instruction/prompt template, a reference-query example layout, a retrieved (state, outcome, action) tuple sequence, a relational graph, or transferred per-class statistics — and then run a single upstream phase (broad multi-task supervised tuning, meta-learning over a procedurally generated task distribution, or synthetic-data pretraining) that teaches one frozen model to PARSE that schema and compose a never-seen task's answer from its conditioning inputs at inference. A complementary sub-move skips upstream tuning entirely and instead transfers the reference substrate itself into the query's prediction through a shared learned representation space: interpolating location/spread statistics from similar categories, retrieving nearest reference instances as a first-class input, aligning the target distribution to the source before adaptation, or amplifying a base-vs-adapted density-gradient offset. The load-bearing artifacts are the unified format and the reference substrate the model draws on, not new task-specific parameters. The generalization claim is earned by holding out entire task categories or target distributions and evaluating only there, rather than holding out instances of seen categories.

### Corpus provenance

Parent adapt_via_conditioning. Papers 18, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Choose a single canonical conditioning schema that can express many heterogeneous target tasks as one input-output format, and make the schema carry the task specification implicitly so a never-seen task needs no new parameters. The format itself should be the thing the model learns to read. Verify the schema is more than a thin re-skin of an existing conditioning scheme, because reviewers read a cosmetic reformat as a domain port with no contribution.
2. Assemble the reference substrate the model will compose from: a broad multi-task corpus spanning many task categories, a procedurally generated or synthetic task distribution, or a retrievable bank of reference instances embedded in a shared representation space. Push for breadth across categories rather than depth on one, since a substrate covering a single task or one narrow primitive yields gains that look task-specific and unsurprising however large they are per task.
3. Run one upstream phase that teaches the model to interpret the conditioning format rather than memorize answers — multi-task tuning, meta-learning under a frontier curriculum that tracks the learner's current ability, or synthetic pretraining — or, when skipping upstream tuning, align the query directly to the reference substrate in a shared space (transfer statistics, retrieve neighbors, amplify a distributional offset). Keep 'how to read conditioning' decoupled from 'what the answer is'; collapsing the two quietly reintroduces per-task fitting.
4. Define the generalization test at the level of task categories or target distributions, not held-out instances: exclude entire clusters during the upstream phase and evaluate exclusively on the excluded ones. Audit for overlap between the upstream corpus (and any base-model pretraining) and the evaluation set, because an unaudited leak silently converts the held-out claim into ordinary in-distribution performance and draws a contamination rejection.
5. Isolate the contribution against the adversarial baseline a skeptic reaches for first — a simpler conditioning variant given the same budget, such as nearest-neighbor lookup, a longer raw context, multi-task tuning without your format, or retrieval without the new fusion module — and report exactly where your move wins and where it does not. Comparing only against ablations of your own method, or omitting the cheap alternative entirely, leaves the reported gain unattributable to the proposed mechanism.

### Selection Basis · When to pick this route

Instantiate this tactic when you can both name a single format or shared representation space that expresses your entire target-task family and assemble a broad reference substrate (multi-task corpus, synthetic task distribution, or retrievable bank), so that generalization can be earned by holding out whole categories rather than tuning per task. The clearest trigger is a setting where a parameter-free or near-free conditioning baseline already rivals a much larger trained model, signalling an unexploited structural inductive bias.

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions construct the evaluation so the trivial explanation is structurally impossible: they hold out entire task categories rather than instances, audit train/eval contamination, and run an ablation that toggles the conditioning channel on and off to show the gain comes specifically from conditioning rather than from extra exposure or plain multitask training. Rejected executions leave that loophole open — training on evaluation-domain data while claiming 'no adaptation,' or comparing against baselines that were never given the same conditioning budget — so the improvement cannot be attributed to the mechanism. Accepted papers also name a single load-bearing structural quantity (a shared-feature subset, a pre-adaptation distributional distance, an error-decomposition term, a coverage-versus-ambiguity tradeoff) and show it predicts transfer, whereas rejected papers stack several interacting modules and supply ablations too shallow to isolate which one carries the effect. Finally, accepted work either demonstrates the conditioning recipe across many tasks and domains or precisely characterizes the regime where it beats retraining, while rejected work demonstrates on a single task or omits the obvious simpler comparison — longer context, nearest-neighbor lookup, or plain multitask — that would establish the conditioning's unique value.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample here is thin — only two papers — so this contrast is suggestive rather than firm. Both high-cited-but-not-Oral papers were impactful, reproducible empirical demonstrations that a conditioning recipe works at surprising scale or sample efficiency, but reviewers flagged them as primarily empirical or dataset-curation-driven and left an attribution loophole open, such as the missing train/eval data-overlap analysis needed to defend a 'true zero-shot' claim. The Oral papers in the same family pair the empirical demonstration with a move that isolates why the conditioning works: an ablation that specifically toggles the conditioning signal against a matched non-conditioned multitask baseline, a characterization of the optimization dynamics that motivate the design, or a theoretical account with finite-sample bounds. In short, graduating to Oral appears to require closing the attribution gap — showing not just that conditioning generalizes but mechanistically what makes it generalize — rather than adding raw scale or more benchmarks.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Claiming 'fine-tuning-free' or 'zero-shot' while training splits of the evaluation tasks sit inside your upstream corpus makes the comparison unfair and collapses the generalization claim into in-distribution performance. Assemble the reference substrate the model will compose from: a broad multi-task corpus spanning many task categories, a procedurally generated or synthetic task distribution, or a retrievable bank of reference instances embedded in a shared representation space. Push for breadth across categories rather than depth on one, since a substrate covering a single task or one narrow primitive yields gains that look task-specific and unsurprising however large they are per task. 
- **Microsoft card synthesis** · A conditioning trick shown on a single task, with no generic procedure for finding its analog on other tasks, reads as narrow and unsurprising however large the per-task gain. Run one upstream phase that teaches the model to interpret the conditioning format rather than memorize answers — multi-task tuning, meta-learning under a frontier curriculum that tracks the learner's current ability, or synthetic pretraining — or, when skipping upstream tuning, align the query directly to the reference substrate in a shared space (transfer statistics, retrieve neighbors, amplify a distributional offset). Keep 'how to read conditioning' decoupled from 'what the answer is'; collapsing the two quietly reintroduces per-task fitting. 
- **Microsoft card synthesis** · Porting an established conditioning technique to a new modality without theory for why its similarity signal captures task-relevant structure, paired with only modest gains, reads as an under-theorized transfer that does not clear the bar. Define the generalization test at the level of task categories or target distributions, not held-out instances: exclude entire clusters during the upstream phase and evaluate exclusively on the excluded ones. Audit for overlap between the upstream corpus (and any base-model pretraining) and the evaluation set, because an unaudited leak silently converts the held-out claim into ordinary in-distribution performance and draws a contamination rejection. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - When labels are sparse, fix the estimated distribution rather than the classifier: transferring spread statistics from structurally similar well-sampled categories is near-free and beats adding model capacity. - Teaching a model to parse one unified task format across many task categories makes the format itself the learned skill, enabling transfer to structurally novel held-out categories rather than overfitting to seen task types.

Reject/Incomplete · - Claiming 'fine-tuning-free' or 'zero-shot' while training splits of the evaluation tasks sit inside your upstream corpus makes the comparison unfair and collapses the generalization claim into in-distribution performance. - A conditioning trick shown on a single task, with no generic procedure for finding its analog on other tasks, reads as narrow and unsurprising however large the per-task gain.

## CMP-C04 · Heterogeneous Decomposition · C04

### Tactical pattern

This cluster compresses an over-provisioned trained artifact — model weights, intermediate activations, the KV/state buffer, the sampling trajectory, or a dataset — by exploiting heterogeneity in its components rather than applying one uniform lossy operation. The concrete move: discriminate components by a magnitude-, sensitivity-, influence-, or redundancy-based criterion into a high-impact minority and a near-redundant bulk, then preserve, migrate, residually correct, or retain-at-full-precision the minority while aggressively quantizing, pruning, factorizing, or distilling the bulk. Sibling variants relocate the difficulty instead of stratifying it (offline scale-migration from activations to weights, norm-preserving outlier redistribution across groups, decoupling storage precision from compute precision) or relocate the unit of compression itself (operator-pair joint factorization, nested subsets, per-stage variance-guided formats, two-teacher-steps-to-one trajectory halving). The load-bearing artifact is an error/sensitivity decomposition that bounds how the differentiated treatment recovers the original objective — that analysis, not the partition idea, is what separates the move from heuristic per-component tuning.

### Corpus provenance

Parent heterogeneous_decomposition. Papers 47, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Empirically characterize the resource's component distribution along a candidate discriminating property — magnitude, error-sensitivity, influence, or redundancy — and demonstrate that components fall into structurally distinct populations rather than a homogeneous mass. Do not assert the heterogeneity as folklore or import it from prior work; the value/error distribution that drives the partition is itself a load-bearing piece of evidence, and skipping it leaves reviewers unable to judge either novelty or downstream impact.
2. Define the partition with a criterion tied to the downstream objective that you can defend as distinct from the nearest established discriminator. A proxy any reviewer can immediately recognize as a known technique — roundtrip distortion, raw magnitude, activation covariance, naive double-rounding — will be read as rediscovery unless you show precisely what it captures that the prior criterion does not, and why that difference changes the result.
3. Assign each partition a treatment matched to its property: protect, migrate, residually correct, or retain at full fidelity the high-impact minority, and apply the aggressive lossy operation only to the redundant bulk. When straightforward stratification still leaves a single component dominating the cost, consider relocating the difficulty onto a benign carrier or shifting the unit of compression to a composite that exposes a shared internal degree of freedom invisible at the component level.
4. Supply an error or fidelity decomposition that bounds how the differentiated treatment recovers the uncompressed objective, and make this analysis the spine of the contribution. Without it the method collapses into heuristic per-component tuning that cannot argue the differentiated treatment beats a uniform one — and that uniform-vs-differentiated comparison is the first thing reviewers demand before crediting the partition at all.
5. Validate in the regime where the bottleneck actually bites and against both the strongest uniform baseline and the obvious cheap alternative, reporting the true deployment metric — latency, memory, throughput — rather than a proxy. Toy-scale evidence where the compression problem does not even arise, or proxy-only gains with no measured real-world speedup, will sink an otherwise clean method by leaving its core value proposition unverified.

### Selection Basis · When to pick this route

Pick this instantiation when the resource is a trained, over-provisioned artifact whose components carry wildly unequal functional weight — a tiny outlier or high-influence fraction dominates output quality while the bulk is near-redundant — so any uniform compression collapses at the target ratio and the leverage lies in protecting the few while crushing the many.

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

Oral papers empirically characterize and localize the heterogeneity before exploiting it — they name the specific sub-population (the small set of elements carrying outsized influence, a distinct extreme-value regime confined to particular positions) and exhibit its distribution — whereas rejected papers assert that components differ and apply a partition without ever measuring the property that justifies it. Oral papers prove the partition is load-bearing through an ablation in which uniform treatment collapses, or a matching lower bound showing the separately-handled term is unavoidable; rejected papers cannot attribute their gains to the decomposition because they omit the baseline that would isolate it from added capacity or generic regularization. Oral treatments are derived mechanistically from each component's measured property (a bin allocation from an entropy objective, a residual code sized to the sensitive minority, a per-stage format computed from variance), while rejected ones bolt a standard module — classical distillation, structured dropout, PCA-on-activations, a BatchNorm-like normalization — onto each bucket, which reviewers recognize as relabeled prior art. Finally, oral papers measure the real payoff in binding units (memory, wall-clock, inference steps) and confirm the targeted bottleneck actually constrains the system, whereas rejected papers report parameter-count or FLOP reductions that leave latency unmeasured or regressed, or validate in a regime where the motivating constraint never bites.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample here is moderate (roughly ten distinct papers), so this should be read cautiously. Both groups deliver strong empirical Pareto frontiers and immediately usable artifacts; the separation is that Oral papers add a crisp conceptual inversion or a closed-form/asymptotic guarantee on top of the decomposition, while HC papers more often stop at a strong, well-engineered recipe. HC contributions are repeatedly flagged in their own reviews as reading like a 'technical report' or a 'known result made practical' — a valuable, widely-adopted tool whose conceptual core was already understood — whereas Oral papers reframe the resource itself, decoupling two axes the field had treated as one (storage vs. computation precision, individual operator vs. operator pair, parameter count vs. activation memory) and backing the reframing with theory such as a contraction proof, an exact-minimizer characterization, or a near-tight lower bound. Put concisely: HC is a decomposition that works and gets adopted; Oral is a decomposition that also changes how the community conceptualizes the resource and carries a guarantee that the differentiated treatment is principled rather than heuristic.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Presenting a sensitivity or redundancy proxy as the novelty invites the verdict that it rediscovers known mixed-precision or low-rank results unless it is sharply differentiated from the obvious prior criterion. Define the partition with a criterion tied to the downstream objective that you can defend as distinct from the nearest established discriminator. A proxy any reviewer can immediately recognize as a known technique — roundtrip distortion, raw magnitude, activation covariance, naive double-rounding — will be read as rediscovery unless you show precisely what it captures that the prior criterion does not, and why that difference changes the result. 
- **Microsoft card synthesis** · Omitting comparison against both the strongest uniform baseline and the obvious cheap alternative (SVD/PCA, structured dropout, a natively trained smaller model) leaves reviewers unable to tell whether the partition buys anything at all. Assign each partition a treatment matched to its property: protect, migrate, residually correct, or retain at full fidelity the high-impact minority, and apply the aggressive lossy operation only to the redundant bulk. When straightforward stratification still leaves a single component dominating the cost, consider relocating the difficulty onto a benign carrier or shifting the unit of compression to a composite that exposes a shared internal degree of freedom invisible at the component level. 
- **Microsoft card synthesis** · Validating a storage or throughput claim only on toy-scale models — where the compression bottleneck does not actually bite — undermines the entire motivation no matter how clean the method is. Supply an error or fidelity decomposition that bounds how the differentiated treatment recovers the uncompressed objective, and make this analysis the spine of the contribution. Without it the method collapses into heuristic per-component tuning that cannot argue the differentiated treatment beats a uniform one — and that uniform-vs-differentiated comparison is the first thing reviewers demand before crediting the partition at all. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Preserving the small high-influence fraction at full fidelity while crushing the redundant bulk is what keeps extreme compression near-lossless — uniform treatment fails precisely because that sensitive minority absorbs the largest error. - Outlier difficulty can be a static, relocatable quantity: a norm-preserving rearrangement or an offline scale-migration moves the hard-to-compress mass off the dynamic signal onto a benign carrier, so per-group resolution is no longer hostage to a single extreme value.

Reject/Incomplete · - Presenting a sensitivity or redundancy proxy as the novelty invites the verdict that it rediscovers known mixed-precision or low-rank results unless it is sharply differentiated from the obvious prior criterion. - Omitting comparison against both the strongest uniform baseline and the obvious cheap alternative (SVD/PCA, structured dropout, a natively trained smaller model) leaves reviewers unable to tell whether the partition buys anything at all.

## CMP-C05 · Assumption Audit And Pivot · C05

### Tactical pattern

The shared move is to take an existing identifiability or recovery theorem for hidden structure and pivot on the assumption it requires for that structure to be uniquely recoverable. The dominant swap is trading a distributional assumption — statistical independence of latent factors, a specific parametric/Gaussian or linear mixing map, or access to labels and controlled perturbations — for a structural, architectural, or geometric one: additive or block-separable decoders, an exclusive-assignment support pattern in the generator's Jacobian, feasible-region or inverse-curvature signatures that survive arbitrary smooth mixing, or sparsity imposed on temporal increments and inter-factor influence across ordered windows. A second variant relaxes an all-or-nothing structural regularity to partial/local compliance, or lifts a recovery rule from IID to exchangeable/non-IID data by substituting the correct latent-variable decomposition for the independence factorization. In every case the payoff is a re-proven recovery of the hidden factors, causal graph, or model parameters up to the field's standard ambiguity class (permutation, sign-flip, component-wise invertible reparameterization, or linear transform), then operationalized as a regularizer or estimator.

### Corpus provenance

Parent assumption_audit_and_pivot. Papers 50, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Pin down the single assumption the existing recovery or identifiability result rests on — statistical independence of the hidden factors, a linear or specific parametric mixing/observation map, access to labels or controlled perturbations, IID sampling, or an all-or-nothing structural regularity every component must satisfy. State it so precisely that the prior proof demonstrably collapses without it. If you cannot show the proof breaks when the assumption is removed, the assumption is not load-bearing and the pivot will read as cosmetic.
2. Identify a substitute condition of a DIFFERENT kind that carries the same identifying power but that your setting plausibly satisfies. The highest-yield swaps trade a distributional assumption for a structural, architectural, or geometric one — additive or block separability of the decoder, an exclusive-assignment support pattern, a feasible-region or curvature signature that survives nonlinear transformation, sparsity over temporal increments — or trade global compliance for local/partial compliance. Avoid merely bolting one framework onto another while keeping both original assumptions; a union of two methods rarely earns a new guarantee.
3. Re-derive recovery up to the field's accepted ambiguity class — permutation, sign-flip, component-wise invertible reparameterization, or linear transform — and prove your substitute condition ALONE is sufficient, not merely correlated with recovery. Name the equivalence class explicitly and exhibit it; a guarantee that cannot state what it recovers things up to is not yet a guarantee, and asserting 'consistency' or 'identifiability' the proof never establishes collapses the contribution under review.
4. Confirm the pivot opens a genuinely new regime rather than relabeling the old one: exhibit a concrete setting your relaxed condition admits and the prior assumption excluded, and verify the new condition is checkable or enforceable in practice. If the relaxed condition is as hard to verify as the original was to satisfy, or if it silently smuggles the old assumption back in, the contribution will not survive scrutiny.
5. Operationalize the theorem as a regularizer, estimator, or algorithm that actually enforces the condition the proof requires, and demonstrate recovery empirically precisely where the original assumption fails. Close the theory-practice gap — an identifiability condition the algorithm neither enforces nor verifies undermines both soundness and significance — and show the ambiguity class being resolved on data the prior method could not handle.

### Selection Basis · When to pick this route

Pick this when your goal is to recover hidden/latent/causal/generative structure and the bottleneck is an existing identifiability result whose precondition fails in your setting. The decisive signal is that a different KIND of constraint already present in your data or architecture (a structural separability, a geometric signature, sparsity, sequential context) plausibly carries the identifying information the prior distributional or parametric assumption was supplying.

### Differentiation vs. sibling routes

This cluster's pivot targets an IDENTIFIABILITY assumption and re-proves recovery of hidden latent, causal, or generative structure up to an ambiguity class — the deliverable is a recovery theorem with a named equivalence class. Sibling cluster 1 also lives in representation learning but its tactic is architectural mechanism design (instantiating a structural prior as a dual-branch distributional-divergence module); it adds a mechanism, not a proof that the latent structure is recoverable. Sibling cluster 29 likewise 'establishes a new property,' yet its object is a projection operator's descent-implies-distance property in constrained optimization, yielding stability classifications of stationary points — a guarantee about optimization iterates, not about recovering ground-truth latent factors. Clusters 11 and 19 also pivot assumptions, but to tighten privacy-composition and distribution-free generalization bounds respectively, again not to identify hidden structure. The signature of cluster 5 versus all of these is the phrase 'recoverable up to permutation/sign/linear transform' as the proof's terminal claim.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions perform three observable moves that rejected ones skip. First, after naming the assumption they verify the pivoted condition concretely — measuring that the weaker condition holds in real or natural data, or that the violated property is reachable by a bounded adversary — whereas rejected papers relax an assumption and immediately substitute an equally strong or unverifiable one (a linear-Gaussian form, an abstract regularity condition with no exhibited satisfying function class). Second, accepted relaxations ship a tightness certificate — a matching lower bound, an exact algebraic equivalence, or an impossibility result — while rejected ones offer only a one-directional upper bound or a bare empirical demonstration, leaving open whether the pivot was the real barrier or just loose analysis. Third, accepted papers establish that prior methods fail precisely because of the audited assumption via an explicit counterexample or failure-case characterization, and for exploits they trace success to a structural pipeline mechanism that becomes a reusable template; rejected papers instead present the work as a generalization or an isolated trick, bundle off-the-shelf components without isolating the load-bearing pivot, or never exercise the theoretical tool they claim as their contribution.

### Top-Tier vs. High-Cited Substrate Gap

With a moderate HC sample (~10 papers, several of them attacks, benchmarks, or scaling studies), the pattern is that HC papers pivot on an assumption and characterize the consequence at scale or package it as urgently needed reusable infrastructure — a power-law fit for an attack, a measured safety/helpfulness trade-off, a large boundary-targeting benchmark, a broadly transferable defense — but typically stop at empirical characterization or a single bound. Oral papers add a tightness certificate on top of the same pivot: a matching lower bound, an exact equivalence, an identifiability proof, or an impossibility/optimality result that converts 'this works and here is how well' into 'this is provably the right lever and here is the exact boundary.' Oral papers also more often formalize the failure modes of prior approaches before presenting the positive result, so the pivot reads as a principled diagnosis rather than a strong empirical finding. Given the sample size this is a tendency rather than a strict law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Stacking two established frameworks and re-proving identifiability of the union reads as incremental unless the pivoted assumption was genuinely load-bearing and the union admits a regime neither framework could reach alone. Identify a substitute condition of a DIFFERENT kind that carries the same identifying power but that your setting plausibly satisfies. The highest-yield swaps trade a distributional assumption for a structural, architectural, or geometric one — additive or block separability of the decoder, an exclusive-assignment support pattern, a feasible-region or curvature signature that survives nonlinear transformation, sparsity over temporal increments — or trade global compliance for local/partial compliance. Avoid merely bolting one framework onto another while keeping both original assumptions; a union of two methods rarely earns a new guarantee. 
- **Microsoft card synthesis** · Advertising an identifiability or 'consistency' property while the proof omits the decisive object — never proving latent identifiability, or excluding part of the model from the guarantee — collapses the contribution the moment a reviewer checks the theorem. Re-derive recovery up to the field's accepted ambiguity class — permutation, sign-flip, component-wise invertible reparameterization, or linear transform — and prove your substitute condition ALONE is sufficient, not merely correlated with recovery. Name the equivalence class explicitly and exhibit it; a guarantee that cannot state what it recovers things up to is not yet a guarantee, and asserting 'consistency' or 'identifiability' the proof never establishes collapses the contribution under review. 
- **Microsoft card synthesis** · Imposing structural constraints to claim interpretability or disentanglement without proving those constraints are sufficient for recovery leaves the result indistinguishable from a post-hoc heuristic. Confirm the pivot opens a genuinely new regime rather than relabeling the old one: exhibit a concrete setting your relaxed condition admits and the prior assumption excluded, and verify the new condition is checkable or enforceable in practice. If the relaxed condition is as hard to verify as the original was to satisfy, or if it silently smuggles the old assumption back in, the contribution will not survive scrutiny. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - A purely architectural constraint on the generative mapping — additive or block separability of the decoder — can fully substitute for distributional independence of the latents, shifting the identification burden from the prior to the geometry of the function. - Geometric signatures such as feasible-region independence or low-rank inverse-curvature structure survive arbitrary smooth nonlinear mixing where algebraic or parametric structure does not, unlocking identifiability without any linearity assumption.

Reject/Incomplete · - Stacking two established frameworks and re-proving identifiability of the union reads as incremental unless the pivoted assumption was genuinely load-bearing and the union admits a regime neither framework could reach alone. - Advertising an identifiability or 'consistency' property while the proof omits the decisive object — never proving latent identifiability, or excluding part of the model from the guarantee — collapses the contribution the moment a reviewer checks the theorem.

## CMP-C06 · Algebraic Equivalence Unification · C06

### Tactical pattern

This cluster operates specifically on probabilistic training objectives — divergences, likelihoods, surrogate losses, variational bounds, and distributional supervision signals — rather than on generic procedures. The signature move is to take an objective currently treated as a fixed default, an unexplained heuristic, or a quantity estimated across multiple stages, prove it is algebraically a special case of (or exactly equal to) a broader parametric divergence family or a principled probabilistic quantity — an ELBO, a log-density gradient, a log-partition function, a decision-theoretic uncertainty functional — and then cash that identity three recurring ways: collapse a multi-stage estimation pipeline into a single loss by showing the intermediate quantity is encoded in the final objective, substitute a better-conditioned member of the now-visible family, or solve in closed form for the optimal member. The objects are concrete — KL versus total-variation versus Rényi versus α-β divergence, reverse-process variance, reward-model logits read as a function of the policy ratio, sample-similarity versus feature-correlation matrices under double normalization — and the verbs are reparameterize, re-anchor, integrate-over-scale, and transpose. The unification is always made load-bearing: the equivalence eliminates a learned module, removes a numerical instability, or yields a provable rate, never merely relabeling.

### Corpus provenance

Parent algebraic_equivalence_unification. Papers 59, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Take an objective the field treats as the single 'natural' choice, an unexplained heuristic, or a multi-stage estimation pipeline, and pin down the implicit distributional quantity it acts on — the divergence being minimized, the likelihood or bound being maximized, the supervision signal being matched. Name the tacit assumption that froze it in that form: that one divergence is canonical, that the intermediate quantity must be learned separately, or that hard/one-hot targets are necessary.
2. Prove an exact algebraic identity that places the objective inside a larger structure — show it is one member of a parametric divergence family, or that it equals a principled probabilistic quantity under a precisely stated constraint (a normalization condition, a residual distribution, a monotone weighting). Keep the identity tight and load-bearing: if the connection is only a loose analogy, or a reinterpretation that merely adds a free parameter without changing what is computed, the move degrades into a hyperparameter study.
3. Cash the identity for concrete leverage instead of relabeling. Collapse the pipeline by showing the intermediate quantity is algebraically encoded in the final objective; or swap in the family member that fixes a NAMED pathology of the original (mass leakage, gradient asymmetry, instability at a regularization limit); or derive the optimal member in closed form. The exploit must change what is computed — remove a learned component, eliminate an instability, or unlock a rate.
4. Make the equivalence's preconditions auditable. State the normalization constraints, regularity conditions, or distributional assumptions the identity requires, and check them empirically rather than asserting them. Equivalence claims that rest on a precondition which may not hold for actually-trained models, or on a vague 'sufficient sample size,' leave the identity hollow precisely where it is invoked.
5. Position the result so it both legitimizes and surpasses the status quo: demonstrate that known methods reappear as special cases (this makes the unification credible) and instantiate at least one genuinely new member that beats them on their own metric while delivering the structural benefit. If special cases only recover prior work with marginal gains and no new member earns its keep, the contribution reads as incremental and the unification appears decorative.

### Selection Basis · When to pick this route

Pick this instantiation when the distinct procedures you suspect coincide are themselves probabilistic objectives — divergences, likelihoods, surrogate losses, or distributional supervision signals — and the payoff is collapsing an estimation pipeline, substituting a better-conditioned divergence, or solving analytically for the optimal family member. If the objects are architectural modules, combinatorial algorithms, or non-probabilistic procedures, the equivalence belongs to a different region of the parent.

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

Accepted work proves an exact algebraic identity — a closed-form reparameterization, change of variables, or loss decomposition — and pins down the precise structural condition under which it holds, then uses the identity to eliminate a stage or component and to derive new objectives or algorithms that post a concrete payoff (major speedup, restored stability, state-of-the-art accuracy). Rejected work instead embeds an existing method inside a broader parametric family whose only new content is a tunable scalar, or chains two existing methods into a pipeline, and labels either move 'unification' without proving the procedures are the same object or showing the generalization fixes the problem it names. Concretely, accepted papers reduce component count and benchmark head-to-head against the very methods they unify, while rejected papers add a term, stage, or knob and validate on a single dataset or with the unified baselines missing. Accepted papers also reattribute the original failure to a newly-exposed structural cause and verify it; rejected papers rest their decomposition on optimality assumptions they cannot confirm hold for trained systems. The dividing line is whether the equivalence subtracts structure and generates something new, versus merely re-describing what already exists.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited (non-oral) sample here is thin — only two papers — so this comparison is tentative and should be read as suggestive rather than settled. Both HC papers deliver a genuine unification or a reusable baseline the community adopts, but neither reframes a widely-held assumption nor collapses a canonical pipeline: one is explicitly characterized as a strong, reproducible combination of existing techniques whose novelty reviewers called incremental, and the other is a solid family-spanning theoretical bound that does not overturn how the field conceptualizes the problem. Oral papers add a reframing move on top of the unification — they make a previously-tacit assumption explicit and then false (two families are secretly the same, a component is eliminable, a failure has a different cause) — and the equivalence immediately spawns new methods with broad, demonstrated impact. In short, HC unifications get adopted as tools or baselines, whereas Oral unifications change what the field believes and what it builds next.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Generalizing a method to a one-parameter divergence family without demonstrating that the new freedom fixes the method's actual named shortcoming reads as an empirical hyperparameter study, not a contribution. Prove an exact algebraic identity that places the objective inside a larger structure — show it is one member of a parametric divergence family, or that it equals a principled probabilistic quantity under a precisely stated constraint (a normalization condition, a residual distribution, a monotone weighting). Keep the identity tight and load-bearing: if the connection is only a loose analogy, or a reinterpretation that merely adds a free parameter without changing what is computed, the move degrades into a hyperparameter study. 
- **Microsoft card synthesis** · Swapping a standard divergence for a fancier one to 'reduce bias' fails when you cannot establish a concrete failure mode of the original that the replacement provably and uniquely repairs. Cash the identity for concrete leverage instead of relabeling. Collapse the pipeline by showing the intermediate quantity is algebraically encoded in the final objective; or swap in the family member that fixes a NAMED pathology of the original (mass leakage, gradient asymmetry, instability at a regularization limit); or derive the optimal member in closed form. The exploit must change what is computed — remove a learned component, eliminate an instability, or unlock a rate. 
- **Microsoft card synthesis** · Reinterpreting an existing loss as a special case of your framework while delivering only marginal gains over that loss leaves reviewers unable to isolate what the framework actually buys. Make the equivalence's preconditions auditable. State the normalization constraints, regularity conditions, or distributional assumptions the identity requires, and check them empirically rather than asserting them. Equivalence claims that rest on a precondition which may not hold for actually-trained models, or on a vague 'sufficient sample size,' leave the identity hollow precisely where it is invoked. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Reinterpreting a model's pre-normalization scalar outputs as unnormalized log-densities lets you re-derive an existing signal as a generative quantity, unlocking a hypothesis that could not even be stated before the identity. - Proving that an optimal per-stage parameter has a closed form in terms of an already-learned signal eliminates a whole learned or hand-tuned component and works training-free on any pretrained model.

Reject/Incomplete · - Generalizing a method to a one-parameter divergence family without demonstrating that the new freedom fixes the method's actual named shortcoming reads as an empirical hyperparameter study, not a contribution. - Swapping a standard divergence for a fancier one to 'reduce bias' fails when you cannot establish a concrete failure mode of the original that the replacement provably and uniquely repairs.

## CMP-C07 · Self Supervised Signal Engineering · C07

### Tactical pattern

Take an already-trained model facing unlabeled distribution shift, continual updates, or fine-tuning instability, and treat its own internal-state readouts — output entropy, per-batch normalization statistics, gradient direction and magnitude, representation centroid/spread, activation-distribution breadth — as the manufactured supervisory signal. The signature move pairs a mechanistic diagnosis that localizes the failure to a specific structural site (a stateful normalization operator corrupting representations pre-gradient, a gradient-dominance shift between informative and redundant example subpopulations, a drifting representation moment, a collapsing activation distribution) with a surgically confined correction: minimize an entropy/uncertainty or statistic-alignment objective over a minimal lever (normalization affine coefficients, the output head, a low-dimensional conditioning input, a single regularizer or instance reweighting) while the backbone stays frozen. Because a label-free internal signal invites a degenerate solution, the tactic always bolts on an explicit stabilizer — sharpness/flatness penalty, high-gradient-sample filtering, source-distribution prior anchoring, or a two-time-scale update. The distinctive verbs are diagnose-localize, minimize-on-a-tiny-lever, and stabilize-against-collapse — not generate-pseudo-labels-and-filter.

### Corpus provenance

Parent self_supervised_signal_engineering. Papers 22, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Resist patching the loss function first; instead trace the dynamics failure to its actual structural origin. Determine whether the pathology lives in the forward computation (a stateful operator or stale running statistic that corrupts representations before any gradient is taken), in the gradient (a dominance shift between informative and redundant example subpopulations), or in the representation (a drifting distributional moment or a collapsing activation distribution). Skipping this localization and instead applying a generic symptom-level fix is the most common way to produce an incremental contribution indistinguishable from prior work.
2. Choose an internal, label-free readout that exposes the localized failure as a measurable scalar or distribution — output entropy, gradient magnitude or direction alignment, a representation moment shift, an activation-breadth metric. Critically, verify the surrogate stays valid under the actual deployment assumptions: if it only holds under model calibration, a stationary shift, a known finite set of shift types, or covert access to target labels, it will break exactly when deployment conditions diverge from those premises.
3. Confine the correction to the smallest lever that can still move the target quantity — a parameter subset (normalization affine coefficients, the output head), a low-dimensional conditioning input, a single regularizer term, or an instance reweighting — and keep the backbone frozen. This simultaneously makes label-free or gradient-free optimization tractable and prevents the manufactured signal from overwriting the learned structure you are trying to preserve, which full unrestricted updates routinely destroy.
4. Anticipate that an unsupervised internal signal, left alone, drives the model toward a degenerate solution (all inputs collapsing to one output mode, runaway error accumulation across a sequential stream). Add an explicit stabilizer matched to the collapse mode — a sharpness/flatness penalty, filtering out high-gradient unreliable instances, anchoring to the source-distribution prior as a persistent mixture component, or a two-time-scale update that keeps the critic ahead of the learner.
5. Demonstrate that the internal signal genuinely tracks the target quantity rather than coincidentally correlating with it — through a causal intervention (re-engage, re-weight, or ablate the identified site and observe the predicted effect), a theoretical bound, or stress tests across compound and non-stationary shifts. Then beat both the simplest pre-existing surrogate and the obvious baseline on more than a single dataset family, so reviewers attribute the gain to your new mechanism and not to the prior art your construction resembles.

### Selection Basis · When to pick this route

Pick this cluster when the model is already trained and you face unlabeled distribution shift, continual updates, or fine-tuning instability with no source data, and you can identify an internal-state readout that both localizes the failure and doubles as the optimization signal. Choose a sibling instead if you can afford an iterative retrain-and-filter loop or you control the pretraining objective itself.

### Differentiation vs. sibling routes

This cluster is distinct from sibling cluster 8, whose tactic runs a closed-loop producer–evaluator that generates outputs, assigns provisional pseudo-labels, filters them by an adaptive cutoff, and retrains both components each round: there the manufactured signal is a discrete pseudo-label feeding an iterative retraining loop. Cluster 7 instead minimizes a continuous internal-state objective (entropy, statistic alignment) on a frozen backbone with a surgically tiny lever, and frequently the 'signal' is a diagnostic of learning dynamics rather than a label at all — no generate-filter-retrain cycle. It is equally distinct from sibling cluster 26, which embeds preference/quality signals into the initial pretraining objective; cluster 7 acts post-hoc, at inference or during continual updates on an already-trained model whose representations it is trying to preserve rather than shape from scratch.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions pair the manufactured signal with a mechanistic diagnosis that names the exact quantity the proxy must correct and an explicit curation stage whose removal is shown to break the method; rejected ones run a generate-then-train loop without isolating why the naive signal fails or ablating the filter. Accepted papers convert noisy self-generated estimates into a robust form — pairwise orderings, conditioning variables, or bounded distributional statistics — and back the proxy with a closed-form bound, a scaling law, or an intervention experiment that re-engages or perturbs the signal; rejected papers use the raw signal and defend it with correlation under assumptions (calibration, monotonic improvement, stable sequential self-updating) that reviewers flag as unmet. Accepted papers also run against the specific baseline that would otherwise attribute the gain to extra training or compute and report results under the realistic regime (shifting streams, small batches, held-out domains), whereas rejected papers use artificial setups, omit that isolating baseline, or demonstrate only an intermediate property such as diversity or a new metric without the comparison on the downstream objective. Finally, accepted papers establish a sharp delta from the closest cooperative/self-training/preference prior art, while rejected ones are collapsed by reviewers into 'swap component X.'

### Top-Tier vs. High-Cited Substrate Gap

The HC sample here is moderate (~16 papers) and fairly informative. HC papers earn their citations by shipping an immediately reusable artifact — a drop-in test-time objective, a synthetic-data or self-curation pipeline, a preference dataset or learned reward model — and reviewers frequently note 'limited novelty' or 'direct transfer' yet accept them for filling a high-visibility practical gap. What graduates a paper to Oral is the addition of transferable structural knowledge layered on top of the working trick: a named metric, a stability criterion, a closed-form bound or scaling law, a causal intervention, or a mechanistic decomposition that reframes the problem. Observably, HC contributions optimize the *what* of a known recipe — substituting a higher-fidelity generator into an existing pipeline, assembling a larger or more authentic preference corpus, distilling a synthetic-trained teacher — while Orals derive and validate a *why* (a proof, decomposition, or intervention) that outlives the specific artifact and changes how the community trains or evaluates. The same self-generated-signal move that reads as 'solid engineering' for an HC paper becomes Oral-grade when it is accompanied by a guarantee or a counterintuitive characterized failure mode.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A label-free signal whose validity depends on model calibration silently fails on exactly the deep networks known to be poorly calibrated — validate a surrogate where its core assumption is weakest, not where it is convenient. Choose an internal, label-free readout that exposes the localized failure as a measurable scalar or distribution — output entropy, gradient magnitude or direction alignment, a representation moment shift, an activation-breadth metric. Critically, verify the surrogate stays valid under the actual deployment assumptions: if it only holds under model calibration, a stationary shift, a known finite set of shift types, or covert access to target labels, it will break exactly when deployment conditions diverge from those premises. 
- **Microsoft card synthesis** · Recasting a continuous shift as a discrete, known, finite set of types indexed against a precomputed lookup table collapses the moment an unanticipated or mixed shift arrives. Confine the correction to the smallest lever that can still move the target quantity — a parameter subset (normalization affine coefficients, the output head), a low-dimensional conditioning input, a single regularizer term, or an instance reweighting — and keep the backbone frozen. This simultaneously makes label-free or gradient-free optimization tractable and prevents the manufactured signal from overwriting the learned structure you are trying to preserve, which full unrestricted updates routinely destroy. 
- **Microsoft card synthesis** · Importing a generic continual-learning blending or interpolation technique into a new modality without identifying that modality's specific dynamics lever reads as recombination, not contribution. Anticipate that an unsupervised internal signal, left alone, drives the model toward a degenerate solution (all inputs collapsing to one output mode, runaway error accumulation across a sequential stream). Add an explicit stabilizer matched to the collapse mode — a sharpness/flatness penalty, filtering out high-gradient unreliable instances, anchoring to the source-distribution prior as a persistent mixture component, or a two-time-scale update that keeps the critic ahead of the learner. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Before patching the objective, ask whether the instability actually originates upstream in the forward computation — a stateful aggregation operator or a stale statistic can corrupt representations before any gradient is taken, so fixing the loss leaves the real failure intact. - A label-free quantity others discard as noise — the shifting output-class marginal, ensemble diversity measured in representation rather than output space — is frequently a trackable, exploitable supervisory signal.

Reject/Incomplete · - A label-free signal whose validity depends on model calibration silently fails on exactly the deep networks known to be poorly calibrated — validate a surrogate where its core assumption is weakest, not where it is convenient. - Recasting a continuous shift as a discrete, known, finite set of types indexed against a precomputed lookup table collapses the moment an unanticipated or mixed shift arrives.

## CMP-C08 · Self Supervised Signal Engineering · C08

### Tactical pattern

The shared move is to stand up a controllable generative procedure — a diffusion model, an inverse (artifact→specification) mapper, or an instruction-following generator — and drive it to synthesize candidate training instances that lie beyond the original corpus's support, then route every candidate through a single quality gate before any are used for training. The gate is concrete and varies: a learned quality classifier, the model self-scoring its own outputs, a confidence/uncertainty or per-instance loss threshold, or neighborhood-consistency in a pre-computed feature space. Retained instances are folded back into the training set, and the procedure is usually iterated so each improved model curates a cleaner batch for the next round. The most advanced variants close the loop dynamically — feeding the learner's per-category uncertainty, prediction error, or importance score back to the generator so it concentrates new samples on exactly the regions the current model fails on, making the filter implicit in generation rather than a separate post-hoc stage. The verbs are generate, steer, score, filter, and retrain; the object being manufactured is the training distribution itself.

### Corpus provenance

Parent self_supervised_signal_engineering. Papers 25, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Establish that the binding constraint is the training corpus rather than the learner — coverage holes, label noise, distributional mismatch, or annotation scarcity. State precisely which data defect blocks performance, and rule out that a cheaper non-generative remedy (simple augmentation, reweighting, a small fine-tune) already closes it; skipping this check is what later makes the generative pipeline read as gratuitous complexity.
2. Build or adapt a controllable generator that can reach the under-covered region, not merely resample what already exists. Use a steering handle that is native to the generator — objective-gradient guidance, conditioning vectors, an inverse mapping over naturally occurring artifacts, or importance/uncertainty conditioning — and demonstrate the outputs genuinely extend the support rather than recycling the model's own distributional biases.
3. Define one load-bearing filter that separates usable synthetic instances from noise, and make that criterion the conceptual crux of the contribution. Argue why this specific signal — outcome reachability, distributional faithfulness, neighborhood consistency, self-scored quality, not surface appearance or raw accuracy — is the correct separator. A pipeline whose filter is loosely motivated or interchangeable with any threshold reads as a solution searching for a problem.
4. Retrain on the filtered synthetic set and, where possible, iterate so each improved model curates the next batch. For the strongest form, route the learner's uncertainty, error, or importance back into the generator so synthesis concentrates on current failure regions and filtering becomes implicit — this avoids the wasted compute and redundant samples of a static synthesize-then-filter pass.
5. Close the gap that the manufactured distribution is meant to bridge, explicitly. Show that training on synthetic/filtered data transfers to the real evaluation target (synthetic-to-real, train-eval, or proxy-domain transfer), and benchmark against cheaper alternatives. Demonstrating only an intermediate proxy property (more diversity, a higher correlation) without the downstream target metric, or omitting the transfer evidence, leaves the central premise unvalidated.

### Selection Basis · When to pick this route

Pick this when the diagnosed gap is corpus coverage or label quality — scarce, noisy, biased, or distribution-mismatched data — AND you can build a generator that reaches the missing region together with a filter that keeps only good samples. Choose cluster 7 instead if the problem is training-process instability, or cluster 26 if the signal belongs in the objective rather than in new instances.

### Differentiation vs. sibling routes

This cluster is the arm of the parent methodology that manufactures the supervisory signal as new training INSTANCES — it generates data and filters it. Sibling cluster 7 manufactures stability instead of data: it diagnoses and fixes the adaptation process (biased optimizer estimates, poor upper-layer initialization, premature convergence) in low-data regimes, operating on how the model is trained rather than on what it is trained with. Sibling cluster 26 manufactures an objective-level signal: it embeds preference/quality supervision directly into the pretraining loss function, comparing candidate objectives, rather than synthesizing fresh examples. Only cluster 8 treats a generative procedure as a data factory whose outputs are gated by a quality filter and recycled into the corpus; the distinguishing artifacts here are a controllable generator plus an explicit selection criterion, neither of which appears in 7 (process tuning) or 26 (objective design).

### Top-Tier vs. Deficient/Reject Gap

Accepted executions pair the manufactured signal with a mechanistic diagnosis that names the exact quantity the proxy must correct and an explicit curation stage whose removal is shown to break the method; rejected ones run a generate-then-train loop without isolating why the naive signal fails or ablating the filter. Accepted papers convert noisy self-generated estimates into a robust form — pairwise orderings, conditioning variables, or bounded distributional statistics — and back the proxy with a closed-form bound, a scaling law, or an intervention experiment that re-engages or perturbs the signal; rejected papers use the raw signal and defend it with correlation under assumptions (calibration, monotonic improvement, stable sequential self-updating) that reviewers flag as unmet. Accepted papers also run against the specific baseline that would otherwise attribute the gain to extra training or compute and report results under the realistic regime (shifting streams, small batches, held-out domains), whereas rejected papers use artificial setups, omit that isolating baseline, or demonstrate only an intermediate property such as diversity or a new metric without the comparison on the downstream objective. Finally, accepted papers establish a sharp delta from the closest cooperative/self-training/preference prior art, while rejected ones are collapsed by reviewers into 'swap component X.'

### Top-Tier vs. High-Cited Substrate Gap

The HC sample here is moderate (~16 papers) and fairly informative. HC papers earn their citations by shipping an immediately reusable artifact — a drop-in test-time objective, a synthetic-data or self-curation pipeline, a preference dataset or learned reward model — and reviewers frequently note 'limited novelty' or 'direct transfer' yet accept them for filling a high-visibility practical gap. What graduates a paper to Oral is the addition of transferable structural knowledge layered on top of the working trick: a named metric, a stability criterion, a closed-form bound or scaling law, a causal intervention, or a mechanistic decomposition that reframes the problem. Observably, HC contributions optimize the *what* of a known recipe — substituting a higher-fidelity generator into an existing pipeline, assembling a larger or more authentic preference corpus, distilling a synthetic-trained teacher — while Orals derive and validate a *why* (a proof, decomposition, or intervention) that outlives the specific artifact and changes how the community trains or evaluates. The same self-generated-signal move that reads as 'solid engineering' for an HC paper becomes Oral-grade when it is accompanied by a guarantee or a counterintuitive characterized failure mode.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A cooperative generate-and-filter loop sitting on substantial prior art needs either a demonstrably new mechanism or cross-domain breadth; showing it on a single domain invites the read that the method is domain-specific and incremental. Build or adapt a controllable generator that can reach the under-covered region, not merely resample what already exists. Use a steering handle that is native to the generator — objective-gradient guidance, conditioning vectors, an inverse mapping over naturally occurring artifacts, or importance/uncertainty conditioning — and demonstrate the outputs genuinely extend the support rather than recycling the model's own distributional biases. 
- **Microsoft card synthesis** · A newly proposed quality or gating score must be tightly argued to solve the stated problem under realistic conditions — a loosely-motivated score evaluated in an artificial setup is dismissed as a solution looking for a problem. Define one load-bearing filter that separates usable synthetic instances from noise, and make that criterion the conceptual crux of the contribution. Argue why this specific signal — outcome reachability, distributional faithfulness, neighborhood consistency, self-scored quality, not surface appearance or raw accuracy — is the correct separator. A pipeline whose filter is loosely motivated or interchangeable with any threshold reads as a solution searching for a problem. 
- **Microsoft card synthesis** · Training on synthetically generated data without demonstrating transfer to the real target distribution leaves the core premise unvalidated, no matter how clean the synthetic labels are. Retrain on the filtered synthetic set and, where possible, iterate so each improved model curates the next batch. For the strongest form, route the learner's uncertainty, error, or importance back into the generator so synthesis concentrates on current failure regions and filtering becomes implicit — this avoids the wasted compute and redundant samples of a static synthesize-then-filter pass. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - A controllable generator becomes its own data-augmentation engine when steered by an objective-gradient signal toward high-quality regions outside the corpus boundary, rather than being used only to synthesize in-distribution samples. - The load-bearing stability criterion for a self-training loop is not prediction accuracy but whether the procedure's outputs are distributionally indistinguishable from draws of its training input — reframe the problem around distributional fidelity to bound runaway feedback.

Reject/Incomplete · - A cooperative generate-and-filter loop sitting on substantial prior art needs either a demonstrably new mechanism or cross-domain breadth; showing it on a single domain invites the read that the method is domain-specific and incremental. - A newly proposed quality or gating score must be tightly argued to solve the stated problem under realistic conditions — a loosely-motivated score evaluated in an artificial setup is dismissed as a solution looking for a problem.

## CMP-C09 · Architectural Operator Substitution · C09

### Tactical pattern

Insert a low-sensitivity intermediate object — a linear sketch, a partitioned binary accumulator, a hierarchically-separated tree, a matrix decomposition, a low-rank projection, or a calibrated input-space transform — between the sensitive raw input and the downstream procedure, then attach the privacy/perturbation (or third-party verification) mechanism to that intermediate rather than to the raw input or the final output. The load-bearing artifact is a per-element influence/sensitivity bound on the intermediate: each record toggles a single bit, modifies only a bounded subset of components, degrades the privacy parameter by just √m, or contributes only a gap-normalized residual. That bound proves the noise (or verification) budget no longer scales with the ambient quantity — output dimension, procedure runtime, or solution-set cardinality — that made the naive mechanism intractable. Utility is then shown to match the best unconstrained/non-private baseline for the same task, frequently paired with a matching lower bound that upgrades "cheaper mechanism" to "provably optimal mechanism."

### Corpus provenance

Parent architectural_operator_substitution. Papers 21, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Locate the layer where the costly mechanism currently attaches. The noise injection, perturbation, or verification is typically bolted onto the raw input or the final structured output, and its cost scales with an ambient quantity — dimensionality, runtime, or number of feasible solutions. Recognize this scaling as an artifact of where the mechanism sits, not an intrinsic property of the problem.
2. Find or construct an intermediate representation with provably bounded per-element influence. Look for a compact object the computation already routes through — a sketch, summary, partition, decomposition, or projection — such that any single input element touches only a small, fixed portion of it. The whole tactic lives or dies on this object existing and its influence being literally bounded (one bit, a fixed-size subset, a √m factor), not merely 'small in practice'.
3. Relocate the mechanism onto the intermediate and prove the influence bound as a new structural fact. The bound must be something a re-analysis of the incumbent method would not already yield — a fixed input-independent decomposition, a local leave-one-group-out privacy lemma, a recursive residual-tightening loop. Do not stop at composing two off-the-shelf primitives; a moment-reformulation stacked on a random projection, with no fresh sensitivity insight, reads as 'not a contribution in itself'.
4. Transfer the essential property end-to-end and quantify the gap over the substituted-out approach. Prove the privacy/verification guarantee carries from the intermediate back to the original problem AND that utility matches the strongest unconstrained baseline, ideally with a matching lower bound. A gain that is marginal, or holds only in a narrow regime where existing analyses might match it, will be judged a non-improvement.
5. Instantiate on concrete tasks with airtight internal consistency and a thorough prior-art comparison. Make the claimed bounds in the abstract identical to the proven bounds in the theorems, state every assumption the correctness rests on, and benchmark against the best existing method rather than a strawman. Shaky assumptions, an unverified correctness appeal, or a missing comparison sink the result regardless of how elegant the relocation is.

### Selection Basis · When to pick this route

Pick this when the bottleneck is a per-element sensitivity, disclosure, or verification cost that scales with ambient dimension, runtime, or solution-set size, and there is (or can be built) a compact object the computation routes through whose per-element influence is provably bounded. The tell is a formal privacy/confidentiality/adaptive-adversary constraint where the cost is an artifact of attaching the mechanism to the raw input or final output rather than to that intermediate.

### Differentiation vs. sibling routes

All four clusters substitute a representation, but what the substitution is chosen to preserve differs sharply. Here the surrogate is selected for its bounded per-element influence, and the essential property preserved is a formal privacy/confidentiality/adaptive-correctness guarantee while utility is held at the non-private baseline — the noise or verification mechanism is physically relocated onto the low-sensitivity intermediate. Sibling cluster 14 substitutes representation to preserve and expand the expressivity of pairwise interactions (splitting a unit into content and position vectors and re-deriving the interaction score), where sensitivity to individual records is irrelevant. Sibling cluster 30 reparameterizes a non-convex factored formulation to preserve the optimum while reshaping the optimization landscape, a move aimed at trainability rather than disclosure cost. The distinguishing signature of cluster 9 is that the surrogate's selling point is a provable cap on how much one input element can move it, and the payoff is a privacy-utility (or verification-cost) frontier, not an expressivity or optimization-landscape gain.

### Top-Tier vs. Deficient/Reject Gap

The sharpest observable split is proof versus assertion of preservation: accepted work names a specific, previously-unrecognized structural invariant (a positivity constraint, a low-rank-plus-well-conditioned decomposition, a bounded-sparsity property, a bijective dual) and proves the cheaper surrogate retains the essential quantity, whereas rejected work substitutes an already-known cheaper form and supports equivalence empirically or only on a contrived regime (single experiment, degenerate width, unproven ansatz). Accepted papers go further and pin down necessity — matching lower bounds, proofs that each ingredient alone is insufficient, or a demonstration that training independently recovers the constructed configuration — while rejected papers present one feasible cheaper form without arguing why it is the right one or why the discarded structure was redundant. Accepted work also isolates the substitution's effect with ablations and reports a concrete complexity collapse against the strongest efficient alternatives; rejected work confounds the gain with co-introduced components or compares only to the original expensive baseline. Finally, rejected substitutions frequently leave the true bottleneck untouched (the surrounding modules or the training signal), producing unexplained or saturated gains, whereas accepted ones diagnose the binding constraint correctly before swapping it.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited-but-non-Oral sample here (roughly ten papers) is dominated by strong, immediately adoptable substitutions — disentangled or convolution-generated positional encodings, large-kernel convolutions replacing attention, residual-MLP backbones, anchor-box queries, gather-and-distribute fusion — that win decisively on empirical effectiveness, simplicity, and drop-in usability, and several were explicitly tagged by reviewers as 'incremental' in novelty (the core mechanism recombined from prior art). What lets a substitution graduate to Oral is the addition of a closed formal result that grounds the swap: a provable preservation guarantee (unbiased estimation, numerical stability, simultaneous path-length-and-complexity bounds, a spurious-minima-free landscape theorem), a matching lower bound establishing optimality, or a constructive equivalence that training is then shown to recover — rather than a mechanism whose justification remains empirical. Put concretely, HC papers establish that the cheaper operator works and is widely usable, often releasing code that drives adoption; Oral papers additionally close a theoretical gap or resolve/unify an open question, so the substitution carries both the engineering payoff and a proof of why it must work. The HC sample is small, so this should be read as a directional pattern rather than a hard law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A substitution that is merely two known primitives composed, carrying no new sensitivity bound, reads as 'not enough of a contribution in and of itself.' Find or construct an intermediate representation with provably bounded per-element influence. Look for a compact object the computation already routes through — a sketch, summary, partition, decomposition, or projection — such that any single input element touches only a small, fixed portion of it. The whole tactic lives or dies on this object existing and its influence being literally bounded (one bit, a fixed-size subset, a √m factor), not merely 'small in practice'. 
- **Microsoft card synthesis** · An improvement that holds only in a narrow regime and might be matched by re-analyzing existing methods will be judged a non-improvement, not a contribution. Relocate the mechanism onto the intermediate and prove the influence bound as a new structural fact. The bound must be something a re-analysis of the incumbent method would not already yield — a fixed input-independent decomposition, a local leave-one-group-out privacy lemma, a recursive residual-tightening loop. Do not stop at composing two off-the-shelf primitives; a moment-reformulation stacked on a random projection, with no fresh sensitivity insight, reads as 'not a contribution in itself'. 
- **Microsoft card synthesis** · Porting an aggregation rule across settings collapses when its correctness rests on an assumption that may not hold and the key theorem appeal is not rigorously nailed down. Transfer the essential property end-to-end and quantify the gap over the substituted-out approach. Prove the privacy/verification guarantee carries from the intermediate back to the original problem AND that utility matches the strongest unconstrained baseline, ideally with a matching lower bound. A gain that is marginal, or holds only in a narrow regime where existing analyses might match it, will be judged a non-improvement. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - The highest-yield move is relocating the noise or perturbation from the raw input or final output onto an intermediate representation whose per-element influence is provably bounded. - A less space-efficient structure can be strictly superior for privacy: compression that shrinks memory often raises per-element influence and thereby worsens the privacy-accuracy tradeoff.

Reject/Incomplete · - A substitution that is merely two known primitives composed, carrying no new sensitivity bound, reads as 'not enough of a contribution in and of itself.' - An improvement that holds only in a narrow regime and might be matched by re-analyzing existing methods will be judged a non-improvement, not a contribution.

## CMP-C10 · Characterize Limit Then Surpass · C10

### Tactical pattern

Take an iterative, locally-scoped procedure over a relational or combinatorial structure — neighborhood message-passing, higher-order message passing on complexes, persistence filtration, or per-pivot/per-anchor enumeration — and pinpoint the one structural object it discards for tractability: the overlap pattern among co-occurring neighbors, global geodesic/resistance distance, discrete curvature on edges, bounded-length paths between co-adjacent nodes, a substructure vocabulary, or a color/connectivity-separating set. Formalize the equivalence class this discarding induces as a WL-style separation (or indistinguishability) criterion stated on the procedure's native objects rather than on proxy encodings, then prove the established class conflates objects that differ only in the discarded property. Re-inject that exact object into the procedure's core step — the aggregation kernel, the refinement update, or the enumeration granularity — and prove the augmented operator strictly exceeds the criterion (or, stronger, is incomparable to the canonical hierarchy). The load-bearing constraint is bounding the added cost to linear, quadratic, or polynomial-delay, so the expressivity/efficiency gain avoids the superquadratic lift to higher-order joint representations that the field tacitly treats as the only route upward.

### Corpus provenance

Parent characterize_limit_then_surpass. Papers 15, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Locate the tractability shortcut in an established iterative/local procedure and name the exact structural object it throws away — the unordered-multiset abstraction of local context, the absence of global pairwise distance, flat symmetric aggregation, or per-pivot recomputation. Boundary: this object must be something the procedure provably cannot recover, not merely something it handles suboptimally; a gap that is trivially implied by the model's own assumptions is too weak to count as a blindspot.
2. Formalize the blindspot as a precise separation or indistinguishability criterion on the procedure's NATIVE target objects, not on proxy representations of them. Build the combinatorial certificate — an equivalence class, an explicit pair of objects the procedure conflates, or a complexity barrier — that makes the limit checkable. Boundary: an informal analogy (e.g. 'both steps smooth high frequencies') is not a separation criterion and will be read as an underspecified mechanism.
3. Prove the established method class fails the criterion AND map the current frontier. Exhibit concrete objects the method conflates to show the limit is real, then verify that no already-published method strictly surpasses it. Boundary: a 'surpass' that a recent stronger method already subsumes, or that beats only an un-augmented strawman baseline, is redundant rather than novel.
4. Construct the augmented operator by re-injecting the discarded object into the procedure's core computational step so it becomes first-class structure rather than an attribute or a preprocessing artifact, and prove the result strictly exceeds the criterion (ideally proving incomparability to the canonical hierarchy, which stakes distinct territory). Boundary: a bolt-on formalism that does not demonstrably capture the specific missed invariant is abstraction without advantage.
5. Bound the added cost and benchmark against the strongest competitors. Prove the augmentation preserves tractability — linear/quadratic overhead or polynomial delay — and compare against the strongest expressivity/complexity methods, not just the base procedure. Boundary: unvalidated tractability claims, missing state-of-the-art baselines, or only modest measured gains will sink the contribution even when the theory is clean.

### Selection Basis · When to pick this route

Instantiate as this cluster when the plateaued method is an iterative or locally-scoped procedure over a relational/combinatorial object (graph, cell complex, causal DAG, persistence diagram) and you can name a single discarded structural object — a distance, a cycle, a substructure, a separating set — that you can re-inject into the procedure's core step at bounded cost. As the sole instantiation under this parent, the decisive signal is simply this match of "iterative-local procedure + identifiable discarded structural primitive + re-injection point," rather than a contrast against an alternative tactic.

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions prove a tight, necessary-and-sufficient characterization of the limit and then reuse the very object that proves the impossibility to construct the stronger operator, closing the loop with a strict-separation proof while explicitly retaining the original cost class. Rejected executions break this loop in identifiable ways: they substitute a spectral or structural analogy for the impossibility proof; they characterize a limit that is an artifact of a simplified model and so collapses outside the toy setting; they target a limit that prior or concurrent work already surpasses or subsumes; or they import a formalism that produces no new construction. A further observable split is on evaluation: accepted papers benchmark both power and cost against the full set of competing high-power methods and often supply explicit adversarial counterexamples that motivate the construction, whereas rejected papers omit dedicated baselines, ignore the efficiency axis, or compare only against their own ablation. The distinguishing behavior is therefore the presence of a single load-bearing object that does double duty (proof and construction) plus a proven, tractable strict improvement — not the mere ambition to go 'beyond' a method.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited (non-oral) sample for this methodology is empty — there are zero HC papers in the cluster — so no Oral-versus-HC comparison can be drawn from this data. With only Oral and Reject roles present, the only graduation signal observable here is the Oral-versus-Reject contrast (tight characterization plus a single device serving both impossibility and construction, with a proven tractable strict improvement), and any claim about what separates Oral from merely high-impact-but-non-oral work would be unsupported speculation given the absence of HC exemplars.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Resting the central claim on an informal analogy (two operators 'both smooth high frequencies') instead of a separation proof leaves the mechanism underspecified and the empirical gain unconvincing. Formalize the blindspot as a precise separation or indistinguishability criterion on the procedure's NATIVE target objects, not on proxy representations of them. Build the combinatorial certificate — an equivalence class, an explicit pair of objects the procedure conflates, or a complexity barrier — that makes the limit checkable. Boundary: an informal analogy (e.g. 'both steps smooth high frequencies') is not a separation criterion and will be read as an underspecified mechanism. 
- **Microsoft card synthesis** · Applying existing structural descriptors to a new application domain without formalizing a new limit or constructing a new operator yields a domain study, not a methodological contribution, and reviewers find no transferable novelty. Prove the established method class fails the criterion AND map the current frontier. Exhibit concrete objects the method conflates to show the limit is real, then verify that no already-published method strictly surpasses it. Boundary: a 'surpass' that a recent stronger method already subsumes, or that beats only an un-augmented strawman baseline, is redundant rather than novel. 
- **Microsoft card synthesis** · Claiming a 'maximally expressive' construction that a recently published method already strictly subsumes turns the surpass-the-limit claim into redundant work. Construct the augmented operator by re-injecting the discarded object into the procedure's core computational step so it becomes first-class structure rather than an attribute or a preprocessing artifact, and prove the result strictly exceeds the criterion (ideally proving incomparability to the canonical hierarchy, which stakes distinct territory). Boundary: a bolt-on formalism that does not demonstrably capture the specific missed invariant is abstraction without advantage. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Inserting a computationally cheap intermediate granularity — strictly finer than the baseline's coarse equivalence but far cheaper than full structural matching — captures most of the discriminative signal at linear overhead. - Importing a quantity from continuous geometry to serve as a directly computable certificate can convert a heuristically-described failure mode into a provable structural cause with a surgical remedy.

Reject/Incomplete · - Resting the central claim on an informal analogy (two operators 'both smooth high frequencies') instead of a separation proof leaves the mechanism underspecified and the empirical gain unconvincing. - Applying existing structural descriptors to a new application domain without formalizing a new limit or constructing a new operator yields a domain study, not a methodological contribution, and reviewers find no transferable novelty.

## CMP-C11 · Assumption Audit And Pivot · C11

### Tactical pattern

Every paper here centers on a selection / acquisition / query rule — which instance to keep, which candidate to query, which subset to retain, which component to route to, or when to stop buying information — and pivots the single assumption baked into that rule's criterion or its required structure (a fixed trial count implying linear cost, greedy residual minimization, mean-based centroid selection, a privileged anchor element present in every query, proximity-to-a-reference-distribution as a quality proxy, deterministic always-pick-the-global-best). The pivot takes one of two concrete forms: relax the structural crutch to a weaker condition and re-prove the guarantee (randomize the count, drop the anchor, admit under-converged or biased selections), or reframe the selection task as a different and more tractable problem class — selection→combination, selection→online stopping, selection→optimal control, selection→posterior sampling, selection→ensemble denoising — and import that class's machinery. The invariant deliverable is a re-derived performance certificate for the pivoted rule: a regret bound, competitive ratio, generalization error, approximation ratio, or privacy/resource budget, shown to match or strictly beat the pre-pivot baseline. The verbs are concrete (randomize, decorrelate, decouple, rescale, reweight, reduce-to-an-auxiliary-process) and the objects are always the elements entering or leaving a budgeted choice procedure.

### Corpus provenance

Parent assumption_audit_and_pivot. Papers 33, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Locate the selection, acquisition, query, or stopping rule at the heart of the procedure and name the ONE assumption its criterion or required structure rests on — the cost model it presumes, the object it greedily optimizes, the surrogate it ranks by, or the structural element (an anchor, a fixed count, pointwise monotonicity, a reference distribution) it needs to function. The assumption must be load-bearing: if striking it changes nothing measurable in the guarantee, you have an engineering substitution, not a pivot.
2. Decide between relax and reframe. Relax when the assumption is a conservative crutch a weaker condition can replace (randomize what was fixed, drop the always-present element, admit noisy/under-converged inputs) — then the original guarantee should re-prove under the weaker condition. Reframe when the selection lens itself is the trap and the true objective matches a different problem class (combination, stopping, control, sampling, denoising); adopt that class wholesale rather than patching the selection criterion.
3. Re-derive the formal performance certificate for the pivoted rule in the native currency of the field — regret, competitive ratio, generalization error, approximation ratio, or budget — and prove it matches or strictly beats the pre-pivot baseline. The guarantee must BE the contribution: swapping one criterion for another that merely performs better empirically, with no theorem stating when and why it wins, is the most common way this tactic falls short.
4. Bind the improvement to the pivot by showing the gain collapses if you revert it — the logarithmic-instead-of-linear scaling, the constant-instead-of-spread-dependent ratio, or the tight-instead-of-overcounted bound must vanish when the old assumption is reinstated. Guard the bound's constants: a guarantee whose binding parameter is dataset-dependent or uncontrollable by the practitioner is vacuous in the worst case, and a bound built on a regularity condition the selection mechanism itself violates is self-contradictory.
5. Exhibit the regime where the pivot pays off (many candidates, imperfect heuristics, absent target supervision, costly evaluation, capacity constraints) and confirm the pivoted rule does not silently break a property the original rule protected. Unlocking new behavior by violating an assumption — a new attack, a more flexible selection — while ignoring a guarantee it guarded (detectability, validity, constraint satisfaction, identifiability) draws rejection on the overlooked side effect rather than the headline result.

### Selection Basis · When to pick this route

Pick this when your problem is fundamentally a choice mechanism under a budget — which items, candidates, or queries to keep/acquire, which component to route to, or when to stop — and you suspect the rule's criterion (what it greedily optimizes or ranks by) or a structural precondition it requires (a fixed count, an always-present anchor, proximity to a reference) encodes an assumption that real settings can weaken or that a better-matched problem class would dissolve.

### Differentiation vs. sibling routes

This cluster pivots the assumption embedded in a discrete or sequential choice mechanism — which elements enter or leave a budgeted selection/query procedure — and rebuilds that mechanism's performance certificate. Sibling cluster 19 follows the same outer 'replace-then-rebound' shape but acts on a continuous estimator: it swaps a hard operator (truncation) for a smooth dampening operator inside a fixed variance-reducing correction term and re-derives the generalization bound on the same data the estimator already consumes. The sharp contrast is the OBJECT of the pivot — cluster 11 alters a combinatorial/sequential rule about which items are picked, retained, or queried (and frequently reframes selection into a different problem class like stopping or control), whereas cluster 19 alters the analytic form of an estimator without changing what data flows into it. Where cluster 19 stays inside one estimator family, cluster 11's hallmark move is changing the problem class the choice belongs to.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions perform three observable moves that rejected ones skip. First, after naming the assumption they verify the pivoted condition concretely — measuring that the weaker condition holds in real or natural data, or that the violated property is reachable by a bounded adversary — whereas rejected papers relax an assumption and immediately substitute an equally strong or unverifiable one (a linear-Gaussian form, an abstract regularity condition with no exhibited satisfying function class). Second, accepted relaxations ship a tightness certificate — a matching lower bound, an exact algebraic equivalence, or an impossibility result — while rejected ones offer only a one-directional upper bound or a bare empirical demonstration, leaving open whether the pivot was the real barrier or just loose analysis. Third, accepted papers establish that prior methods fail precisely because of the audited assumption via an explicit counterexample or failure-case characterization, and for exploits they trace success to a structural pipeline mechanism that becomes a reusable template; rejected papers instead present the work as a generalization or an isolated trick, bundle off-the-shelf components without isolating the load-bearing pivot, or never exercise the theoretical tool they claim as their contribution.

### Top-Tier vs. High-Cited Substrate Gap

With a moderate HC sample (~10 papers, several of them attacks, benchmarks, or scaling studies), the pattern is that HC papers pivot on an assumption and characterize the consequence at scale or package it as urgently needed reusable infrastructure — a power-law fit for an attack, a measured safety/helpfulness trade-off, a large boundary-targeting benchmark, a broadly transferable defense — but typically stop at empirical characterization or a single bound. Oral papers add a tightness certificate on top of the same pivot: a matching lower bound, an exact equivalence, an identifiability proof, or an impossibility/optimality result that converts 'this works and here is how well' into 'this is provably the right lever and here is the exact boundary.' Oral papers also more often formalize the failure modes of prior approaches before presenting the positive result, so the pivot reads as a principled diagnosis rather than a strong empirical finding. Given the sample size this is a tendency rather than a strict law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Substituting one selection heuristic for another without a theorem stating when and why it wins reads as an engineering combination, not a contribution, no matter how clean the empirical gain. Decide between relax and reframe. Relax when the assumption is a conservative crutch a weaker condition can replace (randomize what was fixed, drop the always-present element, admit noisy/under-converged inputs) — then the original guarantee should re-prove under the weaker condition. Reframe when the selection lens itself is the trap and the true objective matches a different problem class (combination, stopping, control, sampling, denoising); adopt that class wholesale rather than patching the selection criterion. 
- **Microsoft card synthesis** · Pivoting an assumption the community treats as a reasonable modeling choice — rather than first proving it a genuine restriction — leaves both motivation and novelty in doubt. Re-derive the formal performance certificate for the pivoted rule in the native currency of the field — regret, competitive ratio, generalization error, approximation ratio, or budget — and prove it matches or strictly beats the pre-pivot baseline. The guarantee must BE the contribution: swapping one criterion for another that merely performs better empirically, with no theorem stating when and why it wins, is the most common way this tactic falls short. 
- **Microsoft card synthesis** · A re-derived guarantee whose binding constant is dataset-dependent and cannot be controlled by the practitioner is vacuous in the worst case and fails to convince. Bind the improvement to the pivot by showing the gain collapses if you revert it — the logarithmic-instead-of-linear scaling, the constant-instead-of-spread-dependent ratio, or the tight-instead-of-overcounted bound must vanish when the old assumption is reinstated. Guard the bound's constants: a guarantee whose binding parameter is dataset-dependent or uncontrollable by the practitioner is vacuous in the worst case, and a bound built on a regularity condition the selection mechanism itself violates is self-contradictory. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Randomizing a quantity the analysis silently treats as fixed — a trial count, a stopping time — can convert linear cost accumulation into logarithmic by recasting repeated selection as a single selection mechanism. - When choosing among candidates is intractable for want of target-side supervision, abandoning the selection lens entirely for a combination lens can recover a provable bound that selection framing could never deliver.

Reject/Incomplete · - Substituting one selection heuristic for another without a theorem stating when and why it wins reads as an engineering combination, not a contribution, no matter how clean the empirical gain. - Pivoting an assumption the community treats as a reasonable modeling choice — rather than first proving it a genuine restriction — leaves both motivation and novelty in doubt.

## CMP-C12 · Architectural Operator Substitution · C12

### Tactical pattern

Within a deep, multi-stage compositional architecture (layered network, stacked blocks, probabilistic circuit), this cluster relocates or swaps a *structural slot* rather than tuning weights: it moves where trainable parameters live (from nodes to inter-unit connections; from stored interaction scalars to coordinate geometry), rewires the inter-stage routing topology (skip-connection target redirected from the adjacent stage to the final aggregation point; carry-forward state pulled from two stages back; prior-unit outputs consumed as first-class inputs), or substitutes the per-stage aggregation/representation primitive (full summation → max/min extremum selection; closed-form density → bijectively equivalent characteristic function; factored dimension-matched determinant → a single overparametrized Pfaffian of arbitrary rank; deep forward passes → role-partitioned lookup tables). The substitute is repeatedly anchored to a classical theorem or a revived classical representation that fits the same slot, and the move is accompanied by a proof or a curvature/gradient-dynamics measurement showing the essential property (expressivity, required symmetry, gradient flow, capacity equivalence) survives while a cost/expressivity property changes.

### Corpus provenance

Parent architectural_operator_substitution. Papers 18, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Locate the cost or expressivity bottleneck inside the multi-stage pipeline and pin it to one concrete structural degree of freedom — the *placement* of trainable parameters, the *wiring* between stages, or the *primitive operator* that aggregates or represents at each stage. Name the exact element you intend to move or swap; pointing only at 'the architecture is expensive' or 'this module over-generalizes' reads as an undifferentiated tweak and gives reviewers nothing to evaluate as a contribution.
2. Identify a surrogate that can occupy the same structural slot while changing the targeted property — ideally one grounded in a classical theorem, a bijectively equivalent representation, or a revived classical construction that the field had dismissed or never connected to this slot. Re-derive why the surrogate fits *this* problem's structure; a surrogate lifted wholesale from a separate application domain, with a coupling mechanism bolted on, will be read as borrowing rather than insight unless its fit to the target task is argued from first principles.
3. Prove or directly measure that the substitution preserves the essential property the architecture relied on — universal approximation, a required symmetry or constraint, stable gradient flow, or an exact capacity/representational equivalence between old and new slot. The preservation argument must reveal new structure: a proof that is a trivial adaptation of an existing result, or that establishes a property orthogonal to the one the swap was meant to buy, leaves the load-bearing claim unsupported.
4. Demonstrate that the surrogate not only matches the original but *unlocks something the original could not* — a strictly larger object class, configuration-agnostic generalization, symbolic extractability, emergent compression, or a property (parallelism, constant-time inference, manifold faithfulness) that the original slot structurally forbids. Showing mere parity, or a marginal metric gain at added cost, collapses the work into an incremental variant of the architecture it replaces.
5. Validate the unlocked gain in the exact regime and at the scale where it is claimed, against baselines matched to that specific property. Reporting a secondary proxy — throughput without accuracy, toy-scale data, or no matched-compression/matched-parameter comparison — while leaving the headline property unverified is the single most common reason an otherwise-sound substitution is rejected.

### Selection Basis · When to pick this route

Pick this when the bottleneck lives in a staged network's structural plumbing — where trainable parameters sit, how stages connect, or what operator aggregates per stage — and you can name a classical-theorem-grounded or bijectively-equivalent surrogate that fits that exact slot while flipping a cost or expressivity property. Choose a scoring-function decomposition (14) instead if the bottleneck is inside a single interaction term, or an estimator reparameterization (30) if it is in the optimization landscape rather than the forward graph.

### Differentiation vs. sibling routes

This cluster targets the macro-structural plumbing of deep compositional networks — parameter locus, skip/routing topology, and per-stage aggregation primitive — whereas sibling cluster 14 stays *inside* a single interaction score, disentangling it into factored content×position cross-product terms; cluster 12 papers rewire how stages connect and where parameters sit rather than decomposing one pairwise scoring function. Against cluster 30, which reparameterizes a non-convex *estimation/optimization* problem with a degree-indexed hierarchy to reshape the loss landscape, cluster 12's substitutions act on the forward computation graph itself (which operator aggregates, which connection carries the signal) and keep the network end-to-end trainable, not on the geometry of an estimator's objective. And unlike cluster 9, which reformulates *certification* by shifting from post-hoc artifact inspection to procedure attestation, cluster 12 never touches verification — it swaps the building blocks that produce the forward output.

### Top-Tier vs. Deficient/Reject Gap

The sharpest observable split is proof versus assertion of preservation: accepted work names a specific, previously-unrecognized structural invariant (a positivity constraint, a low-rank-plus-well-conditioned decomposition, a bounded-sparsity property, a bijective dual) and proves the cheaper surrogate retains the essential quantity, whereas rejected work substitutes an already-known cheaper form and supports equivalence empirically or only on a contrived regime (single experiment, degenerate width, unproven ansatz). Accepted papers go further and pin down necessity — matching lower bounds, proofs that each ingredient alone is insufficient, or a demonstration that training independently recovers the constructed configuration — while rejected papers present one feasible cheaper form without arguing why it is the right one or why the discarded structure was redundant. Accepted work also isolates the substitution's effect with ablations and reports a concrete complexity collapse against the strongest efficient alternatives; rejected work confounds the gain with co-introduced components or compares only to the original expensive baseline. Finally, rejected substitutions frequently leave the true bottleneck untouched (the surrounding modules or the training signal), producing unexplained or saturated gains, whereas accepted ones diagnose the binding constraint correctly before swapping it.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited-but-non-Oral sample here (roughly ten papers) is dominated by strong, immediately adoptable substitutions — disentangled or convolution-generated positional encodings, large-kernel convolutions replacing attention, residual-MLP backbones, anchor-box queries, gather-and-distribute fusion — that win decisively on empirical effectiveness, simplicity, and drop-in usability, and several were explicitly tagged by reviewers as 'incremental' in novelty (the core mechanism recombined from prior art). What lets a substitution graduate to Oral is the addition of a closed formal result that grounds the swap: a provable preservation guarantee (unbiased estimation, numerical stability, simultaneous path-length-and-complexity bounds, a spurious-minima-free landscape theorem), a matching lower bound establishing optimality, or a constructive equivalence that training is then shown to recover — rather than a mechanism whose justification remains empirical. Put concretely, HC papers establish that the cheaper operator works and is widely usable, often releasing code that drives adoption; Oral papers additionally close a theoretical gap or resolve/unify an open question, so the substitution carries both the engineering payoff and a proof of why it must work. The HC sample is small, so this should be read as a directional pattern rather than a hard law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Proving the substitute operator preserves universal approximation via a trivial adaptation of known proofs, while never connecting that result to the practical advantage (e.g. sparsification) that motivated the swap, makes the contribution read as incremental. Identify a surrogate that can occupy the same structural slot while changing the targeted property — ideally one grounded in a classical theorem, a bijectively equivalent representation, or a revived classical construction that the field had dismissed or never connected to this slot. Re-derive why the surrogate fits *this* problem's structure; a surrogate lifted wholesale from a separate application domain, with a coupling mechanism bolted on, will be read as borrowing rather than insight unless its fit to the target task is argued from first principles. 
- **Microsoft card synthesis** · Claiming the rewired structure delivers a systems property — such as parallel forward/backward execution — that the underlying algorithm does not actually provide invites reviewers to falsify the headline claim head-on. Prove or directly measure that the substitution preserves the essential property the architecture relied on — universal approximation, a required symmetry or constraint, stable gradient flow, or an exact capacity/representational equivalence between old and new slot. The preservation argument must reveal new structure: a proof that is a trivial adaptation of an existing result, or that establishes a property orthogonal to the one the swap was meant to buy, leaves the load-bearing claim unsupported. 
- **Microsoft card synthesis** · A training-time re-parameterization that yields only marginal accuracy gains at higher training cost, without strong matched-baseline comparisons, reads as added overhead rather than as an insight. Demonstrate that the surrogate not only matches the original but *unlocks something the original could not* — a strictly larger object class, configuration-agnostic generalization, symbolic extractability, emergent compression, or a property (parallelism, constant-time inference, manifold faithfulness) that the original slot structurally forbids. Showing mere parity, or a marginal metric gain at added cost, collapses the work into an incremental variant of the architecture it replaces. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Reviving a classical decomposition theorem the field dismissed as impractical — and showing the dismissal was an artifact of its minimal (shallow) form rather than the theorem itself — is among the highest-yield substitution moves. - Replacing a factored, dimension-matched constraint operator with a single overparametrized operator of arbitrary rank decouples parameter count from input configuration and converts a hand-crafted per-instance selection procedure into a fully end-to-end learnable one.

Reject/Incomplete · - Proving the substitute operator preserves universal approximation via a trivial adaptation of known proofs, while never connecting that result to the practical advantage (e.g. sparsification) that motivated the swap, makes the contribution read as incremental. - Claiming the rewired structure delivers a systems property — such as parallel forward/backward execution — that the underlying algorithm does not actually provide invites reviewers to falsify the headline claim head-on.

## CMP-C13 · Structural Prior Encoding · C13

### Tactical pattern

This cluster's move is to make the relational connectivity topology itself the encoded structural prior: define which entities link to which (and under what relation type), then run message-passing/propagation over that wiring so a specific structural quantity is captured by construction rather than relearned by a generic dense or attention model. Concretely the papers either (a) construct the edge set from geometry or features — project points onto a sphere and take the convex hull to fix edges, reweight edges by a feature-proximity kernel before local diffusion, build BFS dependency networks from a domain schema; (b) match the aggregation operator to each relation's topology — cyclic message-passing for feedback loops, set-membership/hypergraph aggregation for overlapping groups, subspace-decoupled Hodge operators, scalar compatibility potentials over output sequences; or (c) approximate an expensive structural statistic — shared-neighbor counts, local overlap — via propagated compact sketches or cached neighbor histories. The load-bearing object is always the graph/relation wiring or a statistic over it, not a transformation-group symmetry.

### Corpus provenance

Parent structural_prior_encoding. Papers 17, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Name the exact relational object your task depends on — a connectivity pattern, a structural statistic (shared-neighbor counts, local overlap), a relation-typed topology, or a geometric invariant — and state precisely what a generic dense/attention model would otherwise have to relearn. Boundary: if you can only say 'the graph structure' generically rather than a named quantity, you will read as an incremental graph-construction paper.
2. Construct the topology or the operator so that the target object is satisfied or captured by construction: derive edges from geometry or feature proximity, read connectivity from a known schema while assigning each relation type an operator whose inductive bias matches its semantics, or replace a generic operator with a structurally-matched one. Boundary: favor a parameter-free or principled construction over a tunable add-on module — bolting an extra learned block onto an existing pipeline reads as assembly, not contribution.
3. Isolate the load-bearing step and demonstrate via ablation what breaks without it: removing it should collapse the model either to a generic baseline (losing the structural property) or to an intractable one (losing efficiency). Boundary: if deleting your construction leaves performance roughly unchanged, the structure was never load-bearing and the framing is hollow.
4. Attach a guarantee that the construction genuinely captures the claimed structure — an expressiveness proof, a recovery/identifiability result, a combinatorial bound, or an invariance certificate — and pair it with an efficiency or scalability argument. Boundary: a domain-motivated architecture with no guarantee that its wiring captures the claimed structure, and no statistical or expressiveness backing, is the single most common failure here.
5. Validate against the simplest structure-agnostic explanation of the gains (correlation heuristics, a hand-crafted structural-proximity score, a single-stream model) under a realistic, non-inflated evaluation protocol. Boundary: balanced or easy evaluation sets and absent simple baselines routinely hide that a hand-crafted heuristic already matches your construction, which dissolves the motivation for the added structure.

### Selection Basis · When to pick this route

Pick this cluster when your known structure is a relational/connectivity topology — entities joined by typed relations, geometry-induced adjacency, or a domain relational schema — or a named statistic over such a graph, rather than a symmetry group acting on the input. The trigger is that your prior knowledge takes the form 'who is connected to whom and how' (or 'this structural count matters'), not 'the output is invariant to this transformation'.

### Differentiation vs. sibling routes

This cluster is distinct from sibling cluster 16, which also 'encodes structure by construction' but whose structural object is a transformation/symmetry group: cluster 16 makes a base procedure invariant by averaging it over a small representative frame of group transformations (exact symmetrization made cheap), so its move is about group actions on the whole input. Cluster 13's structural object is instead the relational connectivity topology — who connects to whom and under which relation type — and its move is to construct or refine the graph wiring (or the relation-typed operator over it) so a structural statistic or geometric property holds by construction. It is also unlike cluster 20, which targets robustness of a corrupted learner via internal salience alignment rather than encoding any relational topology at all. Where 16 asks 'what transformation leaves the answer unchanged', cluster 13 asks 'what is the connectivity graph and what statistic over it must be preserved'.

### Top-Tier vs. Deficient/Reject Gap

The decisive difference is the presence of a single, provable, load-bearing structural step versus a bundle of plausible ones. Accepted executions state and prove an entailment — that the construction forces the property (equivariant operators ⇒ invariant distribution, frame symmetry ⇒ exact compliance, full-group factoring ⇒ collapsed basins) — and then show empirically that deleting that one step collapses the result; rejected executions instead concatenate borrowed structure-aware modules and cannot point to one mechanism whose removal breaks everything. Accepted work characterizes the *complete* symmetry or equivalence group and operates on the raw representation with structure-respecting operators; rejected work either enforces only a partial/canonical subset (leaving a residual barrier) or pre-projects to lossy invariant scalars. Accepted work pairs the guarantee with a tractable route (a small frame, a native basis, a cached summary) and validates across multiple domains; rejected work often confines a correct result to one restricted architecture or one toy experiment. Most concretely, accepted work isolates the structural prior with an ablation against simpler and incumbent baselines, whereas rejected work repeatedly fails to rule out that a stronger backbone or the extended baseline already accounts for the gains.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample here is moderate (roughly eight distinct papers, several of them strong applications), so this pattern is suggestive rather than definitive. HC papers tend to take an already-established structural-encoding idea and make it work decisively in one important place — porting an iterative corruption-reconstruction process to a new modality, anchoring a forward process at the observation, treating coordinates as recoverable pretraining targets, or enabling training-free editing from a pretrained model — and they earn their citations through immediate, reproducible practical utility and released artifacts. Oral papers instead introduce the *general* structural machinery that reframes a whole class of problems: a continuous-time formulation that exposes a parameter-free law, a complete symmetry characterization, a unifying algebraic duality, or a proof that a small structured subset suffices for exactness. In short, the HC paper instantiates a structural prior excellently in a high-value setting, while the Oral paper proves a foundational or unifying structural result whose reach spans domains or dimensions, so that others build their HC-style applications on top of it.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Combining borrowed modules (global plus local streams, attention plus state tracking) with no genuinely new mechanism reads as incremental even when the combination is sensible. Construct the topology or the operator so that the target object is satisfied or captured by construction: derive edges from geometry or feature proximity, read connectivity from a known schema while assigning each relation type an operator whose inductive bias matches its semantics, or replace a generic operator with a structurally-matched one. Boundary: favor a parameter-free or principled construction over a tunable add-on module — bolting an extra learned block onto an existing pipeline reads as assembly, not contribution. 
- **Microsoft card synthesis** · A domain-grounded architecture lacking any theoretical guarantee that its wiring captures the claimed structure — and lacking a uniqueness or identifiability argument — leaves reviewers unable to credit the structural claim. Isolate the load-bearing step and demonstrate via ablation what breaks without it: removing it should collapse the model either to a generic baseline (losing the structural property) or to an intractable one (losing efficiency). Boundary: if deleting your construction leaves performance roughly unchanged, the structure was never load-bearing and the framing is hollow. 
- **Microsoft card synthesis** · Inheriting the core operator and its constraints from prior work and merely porting them to a new domain collapses the contribution to assembly unless the incremental piece is delineated explicitly. Attach a guarantee that the construction genuinely captures the claimed structure — an expressiveness proof, a recovery/identifiability result, a combinatorial bound, or an invariance certificate — and pair it with an efficiency or scalability argument. Boundary: a domain-motivated architecture with no guarantee that its wiring captures the claimed structure, and no statistical or expressiveness backing, is the single most common failure here. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Separate the structural-information requirement from the expensive mechanism that conventionally supplies it: if a statistic like shared-neighbor counts can be approximated by a cheap propagated summary, you capture expressiveness and efficiency in one move. - A parameter-free construction that simultaneously certifies several previously-competing properties — sparsity, global connectivity, and geometric rigidity via a classical combinatorial bound — beats a tunable module that secures only one.

Reject/Incomplete · - Combining borrowed modules (global plus local streams, attention plus state tracking) with no genuinely new mechanism reads as incremental even when the combination is sensible. - A domain-grounded architecture lacking any theoretical guarantee that its wiring captures the claimed structure — and lacking a uniqueness or identifiability argument — leaves reviewers unable to credit the structural claim.

## CMP-C14 · Architectural Operator Substitution · C14

### Tactical pattern

The cluster's move is to replace the dense O(N²) all-pairs pairwise-interaction operator — softmax self-attention — with a sub-quadratic surrogate while making the contribution the proof that the surrogate retains attention's load-bearing property rather than the raw FLOP reduction. Concrete surrogate constructions recur: factor the softmax kernel through (non-negative) randomized feature maps so its numerator and denominator collapse into cumulative sums evaluated by associativity; swap the dense interaction for depthwise large-kernel convolutions, bidirectional state-space scans, or implicitly parameterized long convolutions interleaved with multiplicative gating; or compress the interaction into structured factored linear maps (block-diagonal × permutation) or hierarchical/sparse routing graphs. A distinct second flavor proves an EXACT algebraic equivalence between attention and a primitive from an adjacent field — continuous Hopfield retrieval, a gated-RNN update, one gradient-descent step, outer-product memory — importing that field's guarantees and reinterpreting what attention computes. In every variant the deliverable is the preserved-property argument: expressive class, receptive-field size, retrieval capacity, or order-preservation.

### Corpus provenance

Parent architectural_operator_substitution. Papers 50, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Localize the cost to one specific operator and write down explicitly the property it must preserve. Pin the bottleneck to a single object — the dense all-pairs interaction, an iterated propagation, a joint tensor product — and name the property whose loss would break the model: expressive class, receptive-field reach, retrieval capacity, or ordering sensitivity. Skipping this and treating the swap as self-evidently cheaper leaves no yardstick for fidelity and invites the 'rigorous but already believed' dismissal.
2. Choose a surrogate whose cheapness comes from an algebraic or structural lever, not from discarding inputs. Pick a primitive — kernel/random-feature factorization, convolution, state-space scan, structured factored matrix, hierarchical or sparse routing — whose lower cost follows from associativity, factorization, or compression so that no element is dropped from the interaction. Surrogates that buy speed by pruning, downsampling, or windowing away interactions tend to trade off the very property named in step 1.
3. Prove the surrogate preserves that property, surfacing the hidden invariant the fast computation secretly depends on. Either derive an approximation/equivalence bound or exhibit an exact algebraic identity, and explicitly identify and enforce the structural precondition the rewrite needs — positivity of the kernel, a low-rank-plus-normal decomposition, an order-preserving parameterization. A fidelity proof that never connects to a consequence, or a swap that silently violates the invariant, is the most common fatal gap.
4. Demonstrate that the substitution itself is the causal driver by controlling every confound. Hold fixed positional encodings, parameter count, added multi-scale or capacity features, and the training recipe so the measured gain cannot be attributed to anything but the operator swap, and benchmark not only against the expensive original but against the existing family of cheaper surrogates. Omitting the surrogate-family baselines makes the work read as a redundant reparameterization, and uncontrolled confounds make the headline conclusion unattributable.
5. Stress-test in the exact regime the substitution targets and state the consequence it unlocks. Evaluate at the scale or input length where the original operator fails — very long sequences, very large element sets, higher representational orders — and articulate what the swap delivers beyond efficiency: a previously infeasible task, a resolved efficiency-versus-quality tradeoff, or imported theory that reframes the operator. Small-scale-only validation, or a swap with no demonstrated downstream consequence, leaves the core promise untested.

### Selection Basis · When to pick this route

Pick this instantiation when the bottleneck is concretely the dense pairwise-interaction (all-pairs / softmax-attention) operator over N elements and you can name a cheaper primitive whose preserved property — expressivity class, receptive field, or retrieval capacity — you can prove or exactly equate. Do not pick it when the operator's cost is acceptable but its mechanism is misunderstood (a re-explanation move) or when the expense lives in estimation/optimization rather than the forward interaction.

### Differentiation vs. sibling routes

This cluster physically removes the operator and installs a cheaper primitive in its place, whereas sibling cluster 12 keeps the module intact and instead re-explains its mechanism — using Hessian curvature spectra to argue landscape flattening, not the conventionally attributed cause, drives generalization; that is a reinterpretation move, the opposite of a substitution. It also differs from sibling cluster 30, whose degree-parameterized reparameterization builds an infinite hierarchy of non-convex estimation problems to ease optimization/identifiability — a reparameterization of an estimation objective, not a cost-driven swap of a forward relational or sequence operator. The defining signature here is a sub-quadratic surrogate for the dense pairwise-interaction operator whose acceptance hinges on a preserved-capacity proof (expressivity, receptive field, retrieval capacity, or order-preservation), rather than on a new mechanistic explanation (cluster 12) or an estimation-tractability reparameterization (cluster 30).

### Top-Tier vs. Deficient/Reject Gap

The sharpest observable split is proof versus assertion of preservation: accepted work names a specific, previously-unrecognized structural invariant (a positivity constraint, a low-rank-plus-well-conditioned decomposition, a bounded-sparsity property, a bijective dual) and proves the cheaper surrogate retains the essential quantity, whereas rejected work substitutes an already-known cheaper form and supports equivalence empirically or only on a contrived regime (single experiment, degenerate width, unproven ansatz). Accepted papers go further and pin down necessity — matching lower bounds, proofs that each ingredient alone is insufficient, or a demonstration that training independently recovers the constructed configuration — while rejected papers present one feasible cheaper form without arguing why it is the right one or why the discarded structure was redundant. Accepted work also isolates the substitution's effect with ablations and reports a concrete complexity collapse against the strongest efficient alternatives; rejected work confounds the gain with co-introduced components or compares only to the original expensive baseline. Finally, rejected substitutions frequently leave the true bottleneck untouched (the surrounding modules or the training signal), producing unexplained or saturated gains, whereas accepted ones diagnose the binding constraint correctly before swapping it.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited-but-non-Oral sample here (roughly ten papers) is dominated by strong, immediately adoptable substitutions — disentangled or convolution-generated positional encodings, large-kernel convolutions replacing attention, residual-MLP backbones, anchor-box queries, gather-and-distribute fusion — that win decisively on empirical effectiveness, simplicity, and drop-in usability, and several were explicitly tagged by reviewers as 'incremental' in novelty (the core mechanism recombined from prior art). What lets a substitution graduate to Oral is the addition of a closed formal result that grounds the swap: a provable preservation guarantee (unbiased estimation, numerical stability, simultaneous path-length-and-complexity bounds, a spurious-minima-free landscape theorem), a matching lower bound establishing optimality, or a constructive equivalence that training is then shown to recover — rather than a mechanism whose justification remains empirical. Put concretely, HC papers establish that the cheaper operator works and is widely usable, often releasing code that drives adoption; Oral papers additionally close a theoretical gap or resolve/unify an open question, so the substitution carries both the engineering payoff and a proof of why it must work. The HC sample is small, so this should be read as a directional pattern rather than a hard law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · If a confound (positional encoding, extra capacity, added multi-scale features) co-varies with your operator swap, the headline conclusion becomes unattributable and reviewers reject it as opportunistic. Choose a surrogate whose cheapness comes from an algebraic or structural lever, not from discarding inputs. Pick a primitive — kernel/random-feature factorization, convolution, state-space scan, structured factored matrix, hierarchical or sparse routing — whose lower cost follows from associativity, factorization, or compression so that no element is dropped from the interaction. Surrogates that buy speed by pruning, downsampling, or windowing away interactions tend to trade off the very property named in step 1. 
- **Microsoft card synthesis** · Comparing your cheaper operator only against the expensive original — never against the existing family of cheaper alternatives — makes it read as a redundant reparameterization rather than an advance. Prove the surrogate preserves that property, surfacing the hidden invariant the fast computation secretly depends on. Either derive an approximation/equivalence bound or exhibit an exact algebraic identity, and explicitly identify and enforce the structural precondition the rewrite needs — positivity of the kernel, a low-rank-plus-normal decomposition, an order-preserving parameterization. A fidelity proof that never connects to a consequence, or a swap that silently violates the invariant, is the most common fatal gap. 
- **Microsoft card synthesis** · An equivalence or approximation proof with no downstream consequence is dismissed as formalizing what the field already assumed to be true. Demonstrate that the substitution itself is the causal driver by controlling every confound. Hold fixed positional encodings, parameter count, added multi-scale or capacity features, and the training recipe so the measured gain cannot be attributed to anything but the operator swap, and benchmark not only against the expensive original but against the existing family of cheaper surrogates. Omitting the surrogate-family baselines makes the work read as a redundant reparameterization, and uncontrolled confounds make the headline conclusion unattributable. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - When two failure modes are conventionally patched separately, showing they share a single root cause lets one operator substitution resolve both at once — a far stronger contribution than two independent fixes. - A linear-time rewrite of a quadratic operator hinges on preserving a hidden algebraic invariant (such as kernel positivity); naming and enforcing that invariant, not the speedup itself, is the load-bearing insight.

Reject/Incomplete · - If a confound (positional encoding, extra capacity, added multi-scale features) co-varies with your operator swap, the headline conclusion becomes unattributable and reviewers reject it as opportunistic. - Comparing your cheaper operator only against the expensive original — never against the existing family of cheaper alternatives — makes it read as a redundant reparameterization rather than an advance.

## CMP-C15 · Generative Process Redesign · C15

### Tactical pattern

These papers re-choose the geometric/structural representation that a 3D synthesis or reconstruction procedure operates over, treating the conventionally-inherited parameterization as a tractability convenience rather than an actual requirement. Concrete moves recur: replace continuous implicit fields (NeRF/SDF MLPs) with explicit discrete primitives (3D Gaussians, sculpted neural points, sphere-initialized tetrahedra); re-parameterize variable-connectivity meshes as a fixed-resolution deformable tetrahedral grid so a standard fixed-tensor diffusion model applies; swap an unsigned distance function for a signed field on an enclosing watertight domain to make open surfaces extractable; store features in explicit sparse 3D voxel grids instead of factored tri-plane latents; or substitute generated pseudo-observations (multi-view, canonical-frame) for missing real ones so an unchanged downstream estimator becomes well-posed. The substitution itself is the load-bearing contribution — the surrounding generative, feed-forward, or simulation machinery is deliberately left standard, and the gain (order-of-magnitude speedup, higher fidelity, a previously unreachable output class) is attributed to the representation alone. The free variable being liberated is the spatial substrate the engine reads and writes, not the engine.

### Corpus provenance

Parent generative_process_redesign. Papers 34, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Name the geometric/structural representation your pipeline inherited by default and ask what it was actually chosen for — almost always the tractability of an upstream step, not the task's true requirement. Pin down the specific downstream failure that representation forces (occupancy pruning that needs dense consistent multi-view signals, unsigned fields that break bisection-based contour extraction, variable connectivity that blocks fixed-tensor generators, factored latents that cap fidelity).
2. Select an alternative representation whose intrinsic structural property removes that failure by construction rather than by an added regularizer. The strongest substitutions exploit a property the alternative already has — a signed field's interior/exterior sign, a grid's identical tensor layout across instances, a volumetric primitive's internal connectivity, an implicit query's constant-time distance — instead of bolting a correction onto the old representation. A swap that merely carries an existing representation into a harder input regime without such a property reads as incremental.
3. Hold the rest of the pipeline fixed and route the swap so the heavy machinery (diffusion, feed-forward reconstructor, simulator, estimator) consumes or emits the new representation unchanged. The contribution should be the substitution; resist accreting bespoke encoders, tokens, or loss terms whose individual necessity you cannot defend, since they dilute the claim into 'engineering integration.'
4. Demonstrate the capability the old representation could not deliver — order-of-magnitude speed, fidelity on a previously unreachable output class, scale to far more elements — and isolate it with an ablation that swaps the representation back to confirm the gain is the representation's doing and not a co-varying trick.
5. Prove the old representation was a false constraint by exhibiting the concrete regime where it provably fails and the new one does not (sparse or uneven inputs, ambiguous supervision gradients, open or non-watertight boundaries). Showing only equivalence, or gains that are marginal and untraceable to the swap, is the dominant reason sound versions of this tactic get rejected.

### Selection Basis · When to pick this route

Pick this when your pipeline's bottleneck — slow convergence, capped fidelity, an output class it cannot reach — traces to the geometric/structural representation it inherited (continuous implicit fields, variable-connectivity meshes, unsigned distances, factored latents, posed-geometry assumptions) rather than to the learning procedure or the loss. The decisive signal is that the representation was adopted for upstream convenience and the task never actually required it.

### Differentiation vs. sibling routes

Where sibling cluster 24 ports the iterative-refinement process itself — a fixed forward-corruption / learned-reverse-denoising loop — to a new output domain while keeping the representation native, this cluster keeps the generative or reconstruction procedure standard and instead swaps the geometric representation it consumes or emits (implicit→explicit primitives, mesh→deformable grid, unsigned→signed enclosing field, real→generated pseudo-observations). Sibling cluster 23 redesigns the conditioning/reference signal — mapping local features to an identity-neutral multi-source average to disentangle content from source attributes — so its free variable is conditioning semantics, not spatial substrate. Compactly: cluster 24 changes the engine's domain, cluster 23 changes what conditions the engine, and this cluster changes the geometric representation the engine reads and writes while leaving the engine intact.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions open by naming the specific conventionally-fixed component they liberate and stating the tacit assumption that kept it fixed, then run an ablation that removes the single redesigned mechanism and shows the result reverts to the standard form — establishing that this component, not something incidental, was the binding constraint. Rejected executions swap the component for a structurally similar alternative but never demonstrate the incumbent's fixed choice was actually limiting anything, so the change reads as a lateral substitution. Accepted papers report a concrete payoff against the strongest incumbent on its hardest benchmark — matching a gold-standard quality score, or an order-of-magnitude reduction in steps or runtime — whereas rejected papers report marginal gains or trade a quality regression for efficiency. Accepted papers isolate one load-bearing change and ablate each added component; rejected papers stack several new modules without per-component ablation, leaving the contribution confounded and unattributable. Finally, accepted papers include the obvious competing efficient method as a baseline, while a recurring rejection trigger is omitting exactly that baseline — the established fast sampler, distillation method, or standard augmentation the redesign must outperform.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited non-oral sample here is sizeable enough (roughly a dozen papers) to compare meaningfully. HC papers typically deliver a strong, immediately usable system whose value is the concrete practitioner gap it closes, and their meta-reviews repeatedly flag the contribution as 'a combination of existing components' or 'incremental' yet accept it for impact and reproducibility. Oral papers add what HC papers usually lack: a principled statement of why the redesigned component is correct — a derived bound, a closed-form construction, convergence or equilibrium theory, or a clean distributional guarantee — that elevates the liberation from a working trick into a transferable principle. Oral papers also tend to validate the reframing as general, spanning conditional and unconditional regimes, multiple tasks, or training-free deployment, rather than demonstrating a single configuration. In short, HC status rewards filling a real gap with a working system; Oral status additionally demands the conceptual or theoretical claim that makes the design defensible beyond its immediate benchmark.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Swapping a representation to survive a harder input regime, without exhibiting a controlled setting where the old representation provably fails, reads as an extension rather than a liberation. Select an alternative representation whose intrinsic structural property removes that failure by construction rather than by an added regularizer. The strongest substitutions exploit a property the alternative already has — a signed field's interior/exterior sign, a grid's identical tensor layout across instances, a volumetric primitive's internal connectivity, an implicit query's constant-time distance — instead of bolting a correction onto the old representation. A swap that merely carries an existing representation into a harder input regime without such a property reads as incremental. 
- **Microsoft card synthesis** · Sound theoretical correctness of a new representation does not survive review when empirical gains over strong baselines are marginal and not shown to fix a real downstream failure mode of competitors. Hold the rest of the pipeline fixed and route the swap so the heavy machinery (diffusion, feed-forward reconstructor, simulator, estimator) consumes or emits the new representation unchanged. The contribution should be the substitution; resist accreting bespoke encoders, tokens, or loss terms whose individual necessity you cannot defend, since they dilute the claim into 'engineering integration.' 
- **Microsoft card synthesis** · A representation borrowed from a neighboring subfield and ported into a new domain is judged incremental unless the paper states exactly what the port resolves that prior representations could not. Demonstrate the capability the old representation could not deliver — order-of-magnitude speed, fidelity on a previously unreachable output class, scale to far more elements — and isolate it with an ablation that swaps the representation back to confirm the gain is the representation's doing and not a co-varying trick. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - A plain observational generative model's learned distribution already encodes enough multi-condition variation to act as implicit structural supervision — projecting a coarse guess onto its manifold turns an implausible sample into a usable pseudo-observation, no structural labels needed. - Re-parameterizing a variable-structure object through a fixed-resolution deformable grid pushes structural variation into per-node scalar values, giving every instance an identical tensor layout so off-the-shelf fixed-input generators apply with zero specialized machinery.

Reject/Incomplete · - Swapping a representation to survive a harder input regime, without exhibiting a controlled setting where the old representation provably fails, reads as an extension rather than a liberation. - Sound theoretical correctness of a new representation does not survive review when empirical gains over strong baselines are marginal and not shown to fix a real downstream failure mode of competitors.

## CMP-C16 · Structural Prior Encoding · C16

### Tactical pattern

Identify the symmetry group that genuinely acts on the problem's data or parameter space — a continuous geometric group (SE(3)/SO(3), scale, gauge), a discrete group (permutation of interchangeable units, sign-alternation), or an algebraic group (Clifford/geometric-algebra, group-commutant) — and then either (a) construct operators that commute with the group action exactly by construction (equivariant message-passing in raw coordinate space, group-averaging over a structured representative frame, equivariant diffusion transition kernels that induce invariant distributions, or a complete basis of equivariant linear maps read off an algebraic duality), or (b) characterize and complete a symmetry group the field has only partially recognized and exploit it for alignment/merging. The load-bearing verbs are derive, enumerate, lift, average, commute, and characterize; the objects are group actions, equivariant operators, frames, transition kernels, commutant bases, and permutation/scaling reparameterizations. The defining commitment is that the invariant/equivariant property is certified analytically rather than approximated by augmentation or learned from data.

### Corpus provenance

Parent structural_prior_encoding. Papers 28, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Pin down the exact symmetry group acting on your data or parameter space, and separate the true effective group from the naive one. Over-claiming the full group when the data only lives on a subgroup orbit needlessly forfeits expressivity, while under-claiming when a richer (often continuous) group is hiding leaves correctness or merging gains on the table — the effective group is itself a non-trivial object to get right.
2. Choose your route: construct operators that commute with the group by construction, or characterize/complete a symmetry group the field has only partially mapped. Either way, account for the admissible maps completely or prove sufficiency. A construction that silently restricts or relaxes the operator space without a completeness argument reads to reviewers as a 'simple variation of standard techniques' rather than a contribution.
3. Derive the operator family analytically — read equivariant maps off an algebraic duality, average a base procedure over a structured representative subset, prove an equivariant transition operator induces an invariant distribution, or lift the group action to an algebra automorphism. The derivation, not the network wiring, is the load-bearing artifact; a theorem with no instantiable operator collapses into 'mathematics in search of an application.'
4. Instantiate the operators as a working module and bind the symmetry to a concrete payoff a generic model cannot obtain for free: state-of-the-art on a geometric task, near-zero-barrier interpolation between independently trained solutions, lossless state-space compression, or sharp sample efficiency. A unified or general symmetry framework that merely matches specialized baselines — rather than beating at least one — converts versatility into a liability.
5. Preserve every property the downstream task depends on while enforcing the symmetry, and verify the construction introduces no defect the guarantee would otherwise mask — broken differentiability, discarded directional signal, or quantization artifacts. Demonstrate the failure of the un-encoded baseline precisely in the regime where the symmetry bites (long iterative rollouts, large instance sizes, off-manifold or arbitrarily-oriented inputs), so the inductive bias is shown to be necessary, not decorative.

### Selection Basis · When to pick this route

Pick this instantiation when the problem carries a mathematically characterizable symmetry group — rotation/translation, permutation of interchangeable units, scaling from operator homogeneity, or an algebraic group — whose orbit the data or parameters genuinely traverse, and you can derive the equivariant operators or enumerate the group exactly. If the relevant structure must instead be discovered empirically or supplied by auxiliary supervision, you are in a sibling cluster, not this one.

### Differentiation vs. sibling routes

This cluster's signature is a group-theoretic equivariance/invariance certificate: a mathematically known symmetry group is baked into operators (or completed and exploited) so the property holds by construction and is never relearned. Sibling cluster 13 instead LEARNS relational structure from data — it augments a learned pairwise interaction-weighting mechanism with a self-supervised relational-link objective, so the structure is discovered and scored rather than derived from a known group; that is the opposite of this cluster's analytic-derivation commitment. Sibling cluster 20 is not about symmetry at all — it aligns a corrupted learner's internal salience/routing distributions to a clean reference for robustness, a representation-matching tactic with no group action in play. Where 13 supplies missing structure through auxiliary supervision and 20 repairs internal routing, this cluster's distinctive move is enforcing or enumerating an exact algebraic symmetry.

### Top-Tier vs. Deficient/Reject Gap

The decisive difference is the presence of a single, provable, load-bearing structural step versus a bundle of plausible ones. Accepted executions state and prove an entailment — that the construction forces the property (equivariant operators ⇒ invariant distribution, frame symmetry ⇒ exact compliance, full-group factoring ⇒ collapsed basins) — and then show empirically that deleting that one step collapses the result; rejected executions instead concatenate borrowed structure-aware modules and cannot point to one mechanism whose removal breaks everything. Accepted work characterizes the *complete* symmetry or equivalence group and operates on the raw representation with structure-respecting operators; rejected work either enforces only a partial/canonical subset (leaving a residual barrier) or pre-projects to lossy invariant scalars. Accepted work pairs the guarantee with a tractable route (a small frame, a native basis, a cached summary) and validates across multiple domains; rejected work often confines a correct result to one restricted architecture or one toy experiment. Most concretely, accepted work isolates the structural prior with an ablation against simpler and incumbent baselines, whereas rejected work repeatedly fails to rule out that a stronger backbone or the extended baseline already accounts for the gains.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample here is moderate (roughly eight distinct papers, several of them strong applications), so this pattern is suggestive rather than definitive. HC papers tend to take an already-established structural-encoding idea and make it work decisively in one important place — porting an iterative corruption-reconstruction process to a new modality, anchoring a forward process at the observation, treating coordinates as recoverable pretraining targets, or enabling training-free editing from a pretrained model — and they earn their citations through immediate, reproducible practical utility and released artifacts. Oral papers instead introduce the *general* structural machinery that reframes a whole class of problems: a continuous-time formulation that exposes a parameter-free law, a complete symmetry characterization, a unifying algebraic duality, or a proof that a small structured subset suffices for exactness. In short, the HC paper instantiates a structural prior excellently in a high-value setting, while the Oral paper proves a foundational or unifying structural result whose reach spans domains or dimensions, so that others build their HC-style applications on top of it.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A layer that relaxes a global symmetry constraint to a subgroup may gain expressivity on paper, but without a proof that the resulting operator family is complete it is dismissed as a special case of known techniques. Choose your route: construct operators that commute with the group by construction, or characterize/complete a symmetry group the field has only partially mapped. Either way, account for the admissible maps completely or prove sufficiency. A construction that silently restricts or relaxes the operator space without a completeness argument reads to reviewers as a 'simple variation of standard techniques' rather than a contribution. 
- **Microsoft card synthesis** · A correct and novel group-theoretic result presented without proofs and without a developed real-world application reads as 'mathematics in search of a problem,' no matter how clean the algebra. Derive the operator family analytically — read equivariant maps off an algebraic duality, average a base procedure over a structured representative subset, prove an equivariant transition operator induces an invariant distribution, or lift the group action to an algebra automorphism. The derivation, not the network wiring, is the load-bearing artifact; a theorem with no instantiable operator collapses into 'mathematics in search of an application.' 
- **Microsoft card synthesis** · A unified symmetry-invariant representation that serves many tasks from a single set of parameters but fails to beat any specialized baseline on any task turns its own versatility into the decisive weakness. Instantiate the operators as a working module and bind the symmetry to a concrete payoff a generic model cannot obtain for free: state-of-the-art on a geometric task, near-zero-barrier interpolation between independently trained solutions, lossless state-space compression, or sharp sample efficiency. A unified or general symmetry framework that merely matches specialized baselines — rather than beating at least one — converts versatility into a liability. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - A tiny structured subset of an intractable transformation family — chosen so the subset itself satisfies a subset-level symmetry property — can replace averaging over the whole family, collapsing the exactness-versus-tractability tradeoff the field had accepted as unavoidable. - Shifting the invariance burden from the representation to the operator — proving an equivariant transition kernel preserves an invariant distribution — lets you model the raw, non-invariant representation directly instead of routing through lossy hand-crafted invariant features.

Reject/Incomplete · - A layer that relaxes a global symmetry constraint to a subgroup may gain expressivity on paper, but without a proof that the resulting operator family is complete it is dismissed as a special case of known techniques. - A correct and novel group-theoretic result presented without proofs and without a developed real-world application reads as 'mathematics in search of a problem,' no matter how clean the algebra.

## CMP-C17 · Targeted Self Supervised Objective · C17

### Tactical pattern

The shared move is to re-engineer the PAIRING/ALIGNMENT geometry of a similarity/contrastive objective — what counts as a positive, a negative, or an alignment target — so that the targeted structural property is the only thing whose encoding minimizes the loss, rather than training generic semantic-invariance. Concretely, papers source the pairing signal from one of three places: the model's own evolving outputs or representation-space neighbors (model-output-derived pseudo-pairs, proximity-mined positives), a complementary view of the same entity (cross-view contrastive alignment, cross-view principal-subspace swap, privileged auxiliary annotations that share the input's representational space), or a graded/ordered attribute axis (continuous-label contrastive, whole-part hierarchical entailment ordering). The decisive technical act is replacing or inverting a default geometric primitive — swapping the inner-product similarity for a property-sensitive one, inverting the specificity direction of an ordering, relocating a reconstruction target into latent space, or exchanging decomposition axes across views. This converts a generic invariance objective into an explicit geometric constraint that writes the property directly into the representation space.

### Corpus provenance

Parent targeted_self_supervised_objective. Papers 15, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Pin down the one structural property the downstream task depends on that generic invariance objectives discard — continuous ordering, whole-part hierarchy, cross-view correspondence, or partition separability — and state precisely why the default representation geometry is blind to it. Resist targeting a vaguely-named property such as 'disentanglement' without an operational definition; an undefined target cannot later be probed, and reviewers treat the central claim as unfalsifiable.
2. Choose where the objective's pairing or alignment signal will come from so that encoding the property is the only path to minimizing the loss: the model's own evolving outputs and representation-space neighbors, a complementary view of the same entity, or a graded attribute axis. Make this sourcing the load-bearing design decision rather than a bolt-on — feeding a frozen off-the-shelf signal generator into an otherwise-unchanged standard objective reads as combining two published systems, not as targeting a property.
3. Identify the single non-obvious substitution or inversion of a geometric primitive that actually makes the pairing encode the property — replace inner-product similarity with a property-sensitive measure, invert an ordering's specificity direction, relocate the reconstruction target into a continuous latent space, or exchange decomposition axes across views. One sharp insight here is what separates a targeted objective from a recombination; if you cannot name a primitive that belongs to neither borrowed component, the contribution will be judged thin.
4. Ground the claim that the objective captures the property instead of asserting it: derive the objective from a latent-variable or information-theoretic model, and/or isolate it with an ablation that removes only the new pairing component, paired with a direct probe of the property itself. Skipping the component-isolating ablation is the dominant rejection trigger, because gains then cannot be attributed to the claimed mechanism rather than to the borrowed backbone.
5. Demonstrate that the property-encoding geometry transfers to downstream tasks and compare against the nearest pair-construction or alignment competitors, not only generic baselines. Omitting the closest pairing-strategy baselines makes any improvement unattributable and converts an otherwise-valid contribution into an 'incremental combination' verdict.

### Selection Basis · When to pick this route

Pick this instantiation when the targeted property is relational or geometric — expressible as which instances should sit near, far, ordered, or aligned-across-views — so it can be injected by reshaping the objective's pairing structure rather than by defining a per-instance prediction target.

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

Accepted papers isolate one load-bearing mechanism and state explicitly what the method collapses to without it — binary contrastive learning, two independent subspace preprocessors, atomic paired contrast, or surface-level clustering — which functions as a proof that the new step, not generic self-supervision, is what encodes the property. Rejected papers' methods already are a composition of known baselines (reconstruction plus contrastive, a frozen predictor plus channel concatenation, recombined mixup variants), so no such collapse argument is possible and the property is asserted rather than uniquely tied to a mechanism. Accepted papers anchor the targeting claim in a generative or latent-variable model or a falsifiable measurement and then ablate that exact component; rejected papers either omit theory or leave it disconnected from the gains, and skip the ablation that would attribute the improvement to the property. Accepted papers also benchmark against the nearest property-specific competitors and probe the representation for the property directly, whereas rejected papers tend to miss the closest baselines and never directly verify that the targeted property is present.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited sample here is thin (only two papers), so this contrast is tentative. Both high-cited papers are cross-view self-supervised methods whose core is a recombination — contrastive plus generative objectives, or within-stream self-supervision plus cross-stream multi-view plus nearest-neighbor mining — and reviewers explicitly flagged their methodological novelty as 'combination plus scaling'; they earned citations by being among the first to formalize a practically valuable paradigm (train-time-only privileged structural information; near state-of-the-art with several times less data) and by shipping a reusable, accessible blueprint. Oral papers, by contrast, add a single non-obvious conceptual inversion — reframing the property as a geometric axis or ordering, inverting the specificity direction, or unifying two steps as a mutually reinforcing loop — backed by a collapse argument and theoretical grounding that ties the objective uniquely to the property. In short, the high-cited work graduates on timing and practical impact while the Oral work graduates on a sharper identifying idea with principled justification, suggesting practical impact can substitute for conceptual sharpness in citations but not in Oral selection.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Concatenating a frozen off-the-shelf predictor's output as an extra input channel injects no novel insight — it reads as combining two published systems regardless of the accuracy gain. Choose where the objective's pairing or alignment signal will come from so that encoding the property is the only path to minimizing the loss: the model's own evolving outputs and representation-space neighbors, a complementary view of the same entity, or a graded attribute axis. Make this sourcing the load-bearing design decision rather than a bolt-on — feeding a frozen off-the-shelf signal generator into an otherwise-unchanged standard objective reads as combining two published systems, not as targeting a property. 
- **Microsoft card synthesis** · Claiming a representation is 'disentangled' or property-specific without an operational definition, a direct probe, or an isolating ablation leaves the central claim ungrounded and unverifiable. Identify the single non-obvious substitution or inversion of a geometric primitive that actually makes the pairing encode the property — replace inner-product similarity with a property-sensitive measure, invert an ordering's specificity direction, relocate the reconstruction target into a continuous latent space, or exchange decomposition axes across views. One sharp insight here is what separates a targeted objective from a recombination; if you cannot name a primitive that belongs to neither borrowed component, the contribution will be judged thin. 
- **Microsoft card synthesis** · Following reconstruction pretraining with a stock nearest-neighbor contrastive pass reads as stacking existing techniques unless you show the new stage reorganizes signal that could not otherwise arise. Ground the claim that the objective captures the property instead of asserting it: derive the objective from a latent-variable or information-theoretic model, and/or isolate it with an ablation that removes only the new pairing component, paired with a direct probe of the property itself. Skipping the component-isolating ablation is the dominant rejection trigger, because gains then cannot be attributed to the claimed mechanism rather than to the borrowed backbone. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Bootstrapping positive/negative pairs from the model's own evolving probabilistic outputs lets representation learning and assignment resolution reinforce each other instead of deadlocking as sequential prerequisites. - Replacing the default inner-product similarity with a property-sensitive measure reframes a continuous attribute as a first-class geometric axis the representation must encode, rather than a label that invariance washes out.

Reject/Incomplete · - Concatenating a frozen off-the-shelf predictor's output as an extra input channel injects no novel insight — it reads as combining two published systems regardless of the accuracy gain. - Claiming a representation is 'disentangled' or property-specific without an operational definition, a direct probe, or an isolating ablation leaves the central claim ungrounded and unverifiable.

## CMP-C18 · Unify Into Shared Representation · C18

### Tactical pattern

The shared move is to take a modality or task family that lacks the exact substrate a mature, dominant recipe depends on — a discrete vocabulary, a fixed-rate sequence, or a known shared embedding — and manufacture that substrate so the recipe transfers unchanged. Concretely: train a vector-quantizer or codebook to discretize a continuous signal (images, audio, motion, speech, gene/feature vectors) into categorical units; serialize a structured signal into the surface form of a dominant modality (numbers-as-strings, rank-sorted feature-names-as-text, rendered pixels, screenshot-to-markup); or fit a lightweight projection/bridge that lands a foreign modality inside a frozen pretrained model's representation space. Then apply the borrowed objective — masked-token prediction, autoregressive next-token generation, or contrastive alignment — identically across modalities through one uniform model, deleting per-modality heads. The load-bearing artifact is the interface (tokenizer, serializer, or projector), not the backbone it feeds.

### Corpus provenance

Parent unify_into_shared_representation. Papers 82, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Locate a modality or task family currently served by bespoke, hand-engineered pipelines, and name the blocking assumption that has kept a mature dominant recipe out of it — usually 'this signal is continuous and has no vocabulary,' 'it needs a specialized architecture,' or 'its representation space is incompatible with the pretrained model.' Treat that assumption as a hypothesis to dissolve, not a fixed constraint. The gap you are exploiting is that the substrate the recipe depends on can be manufactured rather than assumed absent.
2. Construct the interface artifact that makes the new modality conform to the substrate: a learned discretizer that maps the continuous signal to categorical units, a serialization that renders it in the surface form of a mature modality, or a small projection/bridge that lands it inside a frozen pretrained model's representation space. Independently validate that the artifact carries semantic structure — that its tokens or embeddings cluster by meaning rather than surface statistics. A bare plug-and-play swap of an off-the-shelf component, with no evidence the interface itself does work, is the most common way this move is dismissed as engineering.
3. Apply the dominant recipe — masked prediction, autoregressive generation, or contrastive alignment — unchanged across every modality through this interface, holding the architecture uniform and removing modality-specific heads. The claim to defend is that the recipe transfers wholesale. Resist re-introducing bespoke per-modality components, which collapse the system back into the loosely-coupled pipeline you set out to replace.
4. Run controlled ablations that separate the interface's contribution from the raw strength of the borrowed backbone, and include the naive baseline a skeptic will demand — concatenating the auxiliary context into a prompt, querying with labels only, or training the two modalities as separate models. If you cannot show the gain comes from your unification rather than from mere information access or a stronger pretrained component, the central claim is unsupported regardless of headline numbers.
5. Demonstrate a capability the bespoke pipelines were structurally incapable of producing — zero-shot transfer to unseen categories, open-vocabulary querying, or cross-task generalization from one model — and verify it matches or beats purpose-built specialists on the core task, not merely that it exists. Breadth does not excuse a quality gap: a unified model that lags specialists on the primary metric forfeits the unification argument.

### Selection Basis · When to pick this route

Pick this instantiation when your target modality lacks the exact substrate a proven recipe depends on — no discrete vocabulary, no fixed-rate sequence, or a representation space incompatible with a mature pretrained model — so the leverage is manufacturing that substrate (a tokenizer, serializer, or projection bridge) rather than inventing a new objective. It fits especially when a dominant recipe from an adjacent, more mature modality is sitting unused next to a field still building one-off pipelines.

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

Oral papers name the single inherited structural assumption and dissolve it with one clean mechanism, then prove that mechanism is load-bearing through ablations that swap it out — discrete versus continuous prediction targets, error-aware versus plain clustering, per-type losses versus forced quantization. Reject papers instead wire together off-the-shelf components and report aggregate gains without an ablation that isolates the unification from confounds like a stronger backbone, more data, or mere added context, so a simpler explanation survives. Oral papers establish that the shared space is valid before exploiting it — a linear-probe homomorphism check, a codebook-validity argument, a distributional-alignment measurement — whereas rejects assert compatibility and let the end metric be the only evidence. Oral papers demonstrate an emergent capability the bespoke pipeline structurally cannot yield (zero-shot cross-format transfer, open-world generalization) and measure it directly, while rejects name a capability such as faithfulness, intention, or a collaborative signal but never quantify it. Finally, Oral papers validate across multiple tasks, domains, or languages and clear specialized baselines, whereas rejects often validate on one backbone or two datasets and lag state of the art, leaving the added complexity unjustified.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample in this cluster is large and consistent, so the distinction is well grounded. HC papers are typically large-scale, reproducible demonstrations that a shared substrate works and becomes a community reference — a stronger encoder swapped into a cross-modal pipeline, a single generative objective scaled on weak supervision, a pretrained sequence model repurposed for a new modality — and they earn citations by releasing artifacts and setting baselines. But their meta-reviews repeatedly flag the unification move itself as "expected," "a known trend," or "limited methodological novelty": the result confirms a belief rather than overturning one. Oral papers add a non-obvious conceptual reframe on top of comparable execution quality: they pinpoint the specific assumption the field inherited and show, with isolating ablations, that a single mechanism dissolves it — separate losses inside one shared model, asymmetric masking that induces correspondence, output units treated as opaque matchable tokens, or re-scoping the dominant component as an experimental variable. In short, HC equals scalable, useful, reference-setting execution of a somewhat-expected unification, while Oral equals that same execution plus a load-bearing structural insight that is validated as the actual cause of the gains.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Swapping in an off-the-shelf pretrained encoder or a now-standard bridge module reads as plug-and-play engineering unless a controlled ablation isolates the gain from the borrowed component. Construct the interface artifact that makes the new modality conform to the substrate: a learned discretizer that maps the continuous signal to categorical units, a serialization that renders it in the surface form of a mature modality, or a small projection/bridge that lands it inside a frozen pretrained model's representation space. Independently validate that the artifact carries semantic structure — that its tokens or embeddings cluster by meaning rather than surface statistics. A bare plug-and-play swap of an off-the-shelf component, with no evidence the interface itself does work, is the most common way this move is dismissed as engineering. 
- **Microsoft card synthesis** · Omitting the naive baseline — concatenating context into the prompt, querying with labels only, or training modalities separately — leaves reviewers unable to attribute the gain to your interface rather than to raw information access. Apply the dominant recipe — masked prediction, autoregressive generation, or contrastive alignment — unchanged across every modality through this interface, holding the architecture uniform and removing modality-specific heads. The claim to defend is that the recipe transfers wholesale. Resist re-introducing bespoke per-modality components, which collapse the system back into the loosely-coupled pipeline you set out to replace. 
- **Microsoft card synthesis** · Validating the interface on a single backbone or one narrow setting invites rejection on applicability grounds, since the unification claim implies generality. Run controlled ablations that separate the interface's contribution from the raw strength of the borrowed backbone, and include the naive baseline a skeptic will demand — concatenating the auxiliary context into a prompt, querying with labels only, or training the two modalities as separate models. If you cannot show the gain comes from your unification rather than from mere information access or a stronger pretrained component, the central claim is unsupported regardless of headline numbers. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Converting an ill-posed continuous reconstruction target into a well-posed categorical prediction over a learned codebook is what lets a borrowed masked-prediction recipe transfer to a vocabulary-free modality. - A frozen pretrained model's representation space can serve as a universal medium for a foreign modality if you train only a lightweight bridge that maps into it, leaving both backbones untouched and the training cost negligible.

Reject/Incomplete · - Swapping in an off-the-shelf pretrained encoder or a now-standard bridge module reads as plug-and-play engineering unless a controlled ablation isolates the gain from the borrowed component. - Omitting the naive baseline — concatenating context into the prompt, querying with labels only, or training modalities separately — leaves reviewers unable to attribute the gain to your interface rather than to raw information access.

## CMP-C19 · Assumption Audit And Pivot · C19

### Tactical pattern

Across this cluster the pivot lands on the regularity, independence, or boundedness condition that a *statistical certificate* imports for convenience — PAC-Bayes and information-theoretic generalization bounds, regret bounds, sample/query complexity results, and self-normalized tail inequalities. The recurring move is to ask what that condition was actually buying inside the proof, then substitute a strictly weaker sufficient property that still closes the machinery: smooth dampening that controls a correction term's moment-generating function in place of a hard truncation cap, one-sided boundedness in place of full independence, a certifiable functional-concentration property in place of matching a single fixed reference distribution, or variance-isolated adaptive querying in place of a global geometric-spread parameter. Authors then re-derive the certificate so it is either valid in a regime the old assumption excluded (dependent samples, a broad distribution class, zero or near-zero noise, loss of global regularity) or strictly tighter in its leading term. A frequent sub-tactic is to swap a hard structural object for a soft implicit control, or to isolate the true mechanism the discarded assumption was only crudely proxying — for instance, treating path-pooling rather than recursion as the actual source of variance reduction. The objects manipulated are always proof-internal quantities of a probabilistic guarantee, not architectures or algorithmic decompositions.

### Corpus provenance

Parent assumption_audit_and_pivot. Papers 13, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Locate the convenience assumption inside an existing certificate. Within a generalization, regret, sample-complexity, or tail bound, find the specific structural condition the proof imports purely for tractability — uniform boundedness, independent draws, a single fixed reference object, global smoothness of the target, or a parameter assumed away as negligible. The assumption must be one that real settings genuinely violate or that visibly inflates the bound; if relaxing it changes nothing operationally, the contribution will read as cosmetic.
2. Determine the minimal property the assumption was actually buying. Trace where in the bounding argument the condition is consumed and ask what control it supplies, then name the strictly weaker sufficient property that delivers the same control — e.g., a soft operator that implicitly bounds a moment-generating function instead of a hard cap, a one-sided boundedness condition instead of full independence, or a certifiable concentration property instead of distribution matching. The weaker condition must be one your construction provably satisfies, not merely posited or assumed of the data.
3. Re-derive the certificate under the weaker condition and route every downstream result through it. Show that the new guarantee either extends to a regime the old assumption excluded or strictly tightens the leading term, and confirm the relaxed quantity — not an incidental change — is what drives the gain. Critically, the bound must remain non-vacuous in the very regime that motivated the relaxation; a certificate that diverges or goes trivial exactly where it is now claimed to apply is self-defeating.
4. Establish that the move overcomes a genuine obstacle and credit what it supersedes. Situate the new bound against the precise prior results it relaxes and articulate why the lift was non-trivial. A relaxation the field reads as a mechanical application of a known argument, with no novel barrier named and broken, will be judged incremental no matter how clean; over-claiming relative to existing inequalities while under-crediting precedent invites reviewers to discount the whole contribution.
5. Instantiate on a concrete procedure and stress-test in the targeted regime. Demonstrate the certificate where the original assumption failed (small or zero noise, dependent sampling, near-singularity, a broad distribution family), and compare head-to-head against the baseline certificates being relaxed with sensitivity analysis on the new parameters. Avoid hinging the guarantee on a quantity that cannot be computed in the setting of interest, and avoid single-domain validation that leaves the claimed generality and relative tightness unestablished.

### Selection Basis · When to pick this route

Pick this instantiation when the load-bearing assumption sits inside a probabilistic guarantee — a concentration, generalization, regret, or sample-complexity bound — and is a regularity, independence, boundedness, or single-distribution condition the proof imported for convenience that a weaker sufficient property can still close. Choose a sibling instead if you are reframing how a resource cost accumulates, establishing an equivalence between formulations, or proving a new operator property rather than slackening a precondition.

### Differentiation vs. sibling routes

This cluster is the relax-and-re-prove-a-statistical-bound branch of the parent: it weakens a regularity/independence/boundedness condition embedded inside a probabilistic certificate and re-derives the guarantee, never constructing a counterexample or exploit on the violate side. Its nearest sibling is cluster 11, which also tightens probabilistic bounds, but cluster 11 works by re-modeling an accounting/composition mechanism for repeated resource-bounded trials over a shared sensitive pool — it reframes how costs accumulate rather than identifying a weaker sufficient condition for an assumption a bound rests on. Cluster 5, by contrast, establishes exact algebraic equivalences between two model formulations via reparameterization, a duality move with no assumption being relaxed at all, and cluster 29 proves a new structural property of an operator rather than weakening a precondition of a known result. The distinguishing signature here is that the pivoted object is a proof-internal assumption of a concentration/generalization/regret/query-complexity statement, and the payoff is either regime-extension or a strictly smaller leading term.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions perform three observable moves that rejected ones skip. First, after naming the assumption they verify the pivoted condition concretely — measuring that the weaker condition holds in real or natural data, or that the violated property is reachable by a bounded adversary — whereas rejected papers relax an assumption and immediately substitute an equally strong or unverifiable one (a linear-Gaussian form, an abstract regularity condition with no exhibited satisfying function class). Second, accepted relaxations ship a tightness certificate — a matching lower bound, an exact algebraic equivalence, or an impossibility result — while rejected ones offer only a one-directional upper bound or a bare empirical demonstration, leaving open whether the pivot was the real barrier or just loose analysis. Third, accepted papers establish that prior methods fail precisely because of the audited assumption via an explicit counterexample or failure-case characterization, and for exploits they trace success to a structural pipeline mechanism that becomes a reusable template; rejected papers instead present the work as a generalization or an isolated trick, bundle off-the-shelf components without isolating the load-bearing pivot, or never exercise the theoretical tool they claim as their contribution.

### Top-Tier vs. High-Cited Substrate Gap

With a moderate HC sample (~10 papers, several of them attacks, benchmarks, or scaling studies), the pattern is that HC papers pivot on an assumption and characterize the consequence at scale or package it as urgently needed reusable infrastructure — a power-law fit for an attack, a measured safety/helpfulness trade-off, a large boundary-targeting benchmark, a broadly transferable defense — but typically stop at empirical characterization or a single bound. Oral papers add a tightness certificate on top of the same pivot: a matching lower bound, an exact equivalence, an identifiability proof, or an impossibility/optimality result that converts 'this works and here is how well' into 'this is provably the right lever and here is the exact boundary.' Oral papers also more often formalize the failure modes of prior approaches before presenting the positive result, so the pivot reads as a principled diagnosis rather than a strong empirical finding. Given the sample size this is a tendency rather than a strict law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A certificate that goes vacuous or diverges exactly in the regime it was built for is self-defeating; verify non-vacuity where the result must hold, not merely where it is convenient to prove. Determine the minimal property the assumption was actually buying. Trace where in the bounding argument the condition is consumed and ask what control it supplies, then name the strictly weaker sufficient property that delivers the same control — e.g., a soft operator that implicitly bounds a moment-generating function instead of a hard cap, a one-sided boundedness condition instead of full independence, or a certifiable concentration property instead of distribution matching. The weaker condition must be one your construction provably satisfies, not merely posited or assumed of the data. 
- **Microsoft card synthesis** · A relaxation the field reads as a mechanical lift of a known argument will be judged incremental unless a genuinely novel obstacle is named and overcome, even when no reviewer is negative. Re-derive the certificate under the weaker condition and route every downstream result through it. Show that the new guarantee either extends to a regime the old assumption excluded or strictly tightens the leading term, and confirm the relaxed quantity — not an incidental change — is what drives the gain. Critically, the bound must remain non-vacuous in the very regime that motivated the relaxation; a certificate that diverges or goes trivial exactly where it is now claimed to apply is self-defeating. 
- **Microsoft card synthesis** · If the guarantee depends on a quantity that cannot be estimated in the target setting, the theoretical improvement does not transfer to the practical claim the paper makes. Establish that the move overcomes a genuine obstacle and credit what it supersedes. Situate the new bound against the precise prior results it relaxes and articulate why the lift was non-trivial. A relaxation the field reads as a mechanical application of a known argument, with no novel barrier named and broken, will be judged incremental no matter how clean; over-claiming relative to existing inequalities while under-crediting precedent invites reviewers to discount the whole contribution. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Replacing a hard structural cap with a smooth operator can implicitly control the very tail quantity the cap was enforcing, letting the bound close without the boundedness assumption at all. - Full independence is often more than a concentration proof actually needs; a strictly weaker one-sided condition your construction provably satisfies can extend the same guarantee to correlated draws.

Reject/Incomplete · - A certificate that goes vacuous or diverges exactly in the regime it was built for is self-defeating; verify non-vacuity where the result must hold, not merely where it is convenient to prove. - A relaxation the field reads as a mechanical lift of a known argument will be judged incremental unless a genuinely novel obstacle is named and overcome, even when no reviewer is negative.

## CMP-C20 · Structural Prior Encoding · C20

### Tactical pattern

This cluster treats the forward corruption/degradation process itself as the structure to encode: authors prescribe an explicit law that maps the clean target to the observed signal — a noising or mean-reverting stochastic process, a masking schedule, a physics-based formation model, or an orthogonal transform that isolates the artifact in one component — and then construct the recovery or generation operator as the principled reverse of that prescribed law. A single learnable estimator (a score/log-density-gradient network, a denoiser, a reconstruction target, or a component-wise corrector) is trained to fill in only what the forward law leaves underdetermined, so the inverse is obtained by construction rather than as a black-box corrupt→clean regression. The recurring objects are forward processes, reverse-time dynamics, decomposition components, and corruption priors; the recurring verbs are prescribe, reverse, decompose, anchor-at-observation, and reconstruct-from-multiple-views. The highest-yield variants reformulate the forward law so that the reverse unlocks otherwise-inaccessible capabilities — continuous-time integration schemes, closed-form marginals, exact likelihood, or low-variance observation-anchored initialization — instead of merely re-skinning a generic restorer.

### Corpus provenance

Parent structural_prior_encoding. Papers 16, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Write down the forward corruption/degradation/generation process as an explicit prescribed law — a noising kernel, a stochastic evolution, a physical formation model, or a transform that separates the quantity of interest from the artifact. The law must name a non-trivial structure of how clean becomes observed; if you can only train a generic encoder-decoder on corrupt→clean pairs, you have encoded no prior and the move silently degenerates into ordinary supervised regression that ablations expose as unremarkable.
2. Empirically verify the corruption actually lives where you claim before building on it. Isolate the structural component or quantity carrying the degradation (swap or ablate that component across clean and corrupted instances, measure its sensitivity), so the prior rests on a demonstrated equivalence rather than an assertion; an unvalidated 'this component carries the corruption' claim is confoundable and will not survive review.
3. Construct the recovery or generation operator as the principled reverse of the prescribed forward law, so that a single learnable estimator fully specifies the inverse (a reverse-time process from the forward dynamics, an energy-gradient direction, or a component-wise correction). Prefer a reformulation whose reverse unlocks capabilities that were structurally impossible under the original framing — a continuous toolkit, closed-form marginals, exact density, or new sampling schemes — rather than one that only relabels an existing pipeline.
4. Anchor the process to the actual observation wherever possible: set the endpoint, equilibrium, or initialization to the corrupted observation, or aggregate complementary information across multiple corrupted views, instead of inheriting an uninformative reference state wholesale. This keeps the reverse process low-variance and faithful to structure; declining to let the corruption itself anchor the process forfeits the main advantage of having modeled it.
5. Demonstrate the encoded structure — not the backbone — is load-bearing. Ablate the prior against an equal-capacity baseline, test every claimed generality (plug-in, universal, attack-agnostic) across more than one base model, dataset, or corruption type, and report fidelity gains attributable specifically to the reformulation; if improvements cannot be separated from a powerful pretrained backbone or the breadth claim is tested on a single instance, reviewers will credit capacity, not the prior.

### Selection Basis · When to pick this route

Pick this cluster when the structure you can actually write down is a forward corruption/degradation/generation process — you can state, physically model, or decompose how a clean signal becomes the observed one — so recovery or generation can be constructed as its reverse. If instead the known structure is an invariance to a transformation group or a relational graph among co-existing entities, a sibling cluster is the better instantiation.

### Differentiation vs. sibling routes

Unlike sibling cluster 16, which encodes invariance to a transformation group by averaging a base procedure over a small representative frame so a symmetry property holds by construction, this cluster encodes the forward corruption trajectory and builds the reverse of it — the prior here is a degradation/generation dynamics, not a static group action to be respected. It also differs from sibling cluster 13, which encodes relational topology by repurposing learned pairwise interaction weights as link-likelihood scores: cluster 13's structure is a graph over co-existing entities, whereas this cluster's structure is a temporal/generative map between a clean state and its corrupted observation. The distinguishing object is therefore a prescribed forward process — noising, masking, physical degradation, or an artifact-isolating transform — whose inverse becomes the model, rather than a symmetry to enforce or a relational graph to infer.

### Top-Tier vs. Deficient/Reject Gap

The decisive difference is the presence of a single, provable, load-bearing structural step versus a bundle of plausible ones. Accepted executions state and prove an entailment — that the construction forces the property (equivariant operators ⇒ invariant distribution, frame symmetry ⇒ exact compliance, full-group factoring ⇒ collapsed basins) — and then show empirically that deleting that one step collapses the result; rejected executions instead concatenate borrowed structure-aware modules and cannot point to one mechanism whose removal breaks everything. Accepted work characterizes the *complete* symmetry or equivalence group and operates on the raw representation with structure-respecting operators; rejected work either enforces only a partial/canonical subset (leaving a residual barrier) or pre-projects to lossy invariant scalars. Accepted work pairs the guarantee with a tractable route (a small frame, a native basis, a cached summary) and validates across multiple domains; rejected work often confines a correct result to one restricted architecture or one toy experiment. Most concretely, accepted work isolates the structural prior with an ablation against simpler and incumbent baselines, whereas rejected work repeatedly fails to rule out that a stronger backbone or the extended baseline already accounts for the gains.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample here is moderate (roughly eight distinct papers, several of them strong applications), so this pattern is suggestive rather than definitive. HC papers tend to take an already-established structural-encoding idea and make it work decisively in one important place — porting an iterative corruption-reconstruction process to a new modality, anchoring a forward process at the observation, treating coordinates as recoverable pretraining targets, or enabling training-free editing from a pretrained model — and they earn their citations through immediate, reproducible practical utility and released artifacts. Oral papers instead introduce the *general* structural machinery that reframes a whole class of problems: a continuous-time formulation that exposes a parameter-free law, a complete symmetry characterization, a unifying algebraic duality, or a proof that a small structured subset suffices for exactness. In short, the HC paper instantiates a structural prior excellently in a high-value setting, while the Oral paper proves a foundational or unifying structural result whose reach spans domains or dimensions, so that others build their HC-style applications on top of it.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Claiming an architecture carries a domain-matched structural prior while shipping a generic off-the-shelf encoder-decoder collapses the move into ordinary supervised denoising that ablations and weak-baseline comparisons quickly expose. Empirically verify the corruption actually lives where you claim before building on it. Isolate the structural component or quantity carrying the degradation (swap or ablate that component across clean and corrupted instances, measure its sensitivity), so the prior rests on a demonstrated equivalence rather than an assertion; an unvalidated 'this component carries the corruption' claim is confoundable and will not survive review. 
- **Microsoft card synthesis** · An elegant equivalence proof (corruption-recovery equals descent on an energy landscape) earns nothing when the empirical gain over the base method is marginal and the advertised plug-in generality is shown on only a single backbone. Construct the recovery or generation operator as the principled reverse of the prescribed forward law, so that a single learnable estimator fully specifies the inverse (a reverse-time process from the forward dynamics, an energy-gradient direction, or a component-wise correction). Prefer a reformulation whose reverse unlocks capabilities that were structurally impossible under the original framing — a continuous toolkit, closed-form marginals, exact density, or new sampling schemes — rather than one that only relabels an existing pipeline. 
- **Microsoft card synthesis** · Deriving partition labels from a first-principles physical model is undercut when the derivations lack rigor, baselines and ablations are missing, and citation hygiene fails. Anchor the process to the actual observation wherever possible: set the endpoint, equilibrium, or initialization to the corrupted observation, or aggregate complementary information across multiple corrupted views, instead of inheriting an uninformative reference state wholesale. This keeps the reverse process low-variance and faithful to structure; declining to let the corruption itself anchor the process forfeits the main advantage of having modeled it. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Lifting a discrete corruption ladder to a continuous-time forward law unlocks a whole mathematical toolkit — numerical integration schemes and exact likelihood — that was structurally inaccessible in the discrete framing, making the continuous limit operationally enabling rather than merely elegant. - A long-understood classical decomposition can cleanly partition the quantity of interest from the corrupting artifact into independently correctable components, so the separation is achieved with no new theoretical machinery at all.

Reject/Incomplete · - Claiming an architecture carries a domain-matched structural prior while shipping a generic off-the-shelf encoder-decoder collapses the move into ordinary supervised denoising that ablations and weak-baseline comparisons quickly expose. - An elegant equivalence proof (corruption-recovery equals descent on an energy landscape) earns nothing when the empirical gain over the base method is marginal and the advertised plug-in generality is shown on only a single backbone.

## CMP-C21 · Reframe As Solvable Object · C21

### Tactical pattern

This cluster recasts reinforcement-learning and sequential-control problems — which natively require reward signals, action labels, or expert demonstrations — as supervised or generative-sequence-modeling problems by manufacturing the absent supervision from interaction data that already exists. The concrete moves are: retrospectively relabel each collected trajectory's target to the outcome it actually achieved (turning suboptimal traces into optimal demonstrations for pure distribution matching); discretize continuous observations or actions into a token vocabulary and forecast them autoregressively as a sequence; and pre-train a frozen generative world model or behavioral prior on cheap unlabeled/task-agnostic interaction, then route downstream control through it. When labels are entirely absent, the missing reward/action component is itself replaced by a self-supervised proxy — future reachability, multi-step inverse dynamics, latent behavioral modes, or a low-capacity causal bottleneck that recovers a latent action space from consecutive states. The payoff is that mature supervised/generative machinery (transformers, normalizing flows, VQ encoders, maximum-likelihood estimation) applies directly, eliminating online optimization, reward design, or the need for gold-standard demonstrations.

### Corpus provenance

Parent reframe_as_solvable_object. Papers 16, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Identify which supervision component the native formulation silently assumes but cannot obtain — optimal demonstrations, dense reward labels, or ground-truth action annotations — and reframe the bottleneck as a missing-supervision problem rather than an architecture or loss-function problem. The whole tactic hinges on locating the absent ingredient precisely, because the recast will be built around fabricating exactly that ingredient.
2. Choose a target object class whose mature solvers do NOT need the missing component: supervised likelihood / distribution matching, autoregressive sequence prediction, or an invertible generative prior. Prefer an object whose machinery is self-contained and battle-tested in adjacent fields, so the contribution is the reframing plus the substitution, not the invention of a new solver.
3. Manufacture the missing supervision from data that already exists: retrospectively relabel each achieved outcome as its own optimal target, derive a self-supervised proxy signal (future reachability, inverse dynamics, latent mode), or pre-train a frozen generative prior/world model on cheap unlabeled or task-agnostic interaction. Make the substituted signal load-bearing and faithful — avoid exact-algebraic equivalences that hold only under brittle assumptions, since a substitution that is only approximately valid forfeits the guarantees the recast was meant to import.
4. Make the recast tractable by compressing the continuous, high-dimensional native space into the object's natural representation — tokenize observations/actions into a discrete vocabulary, quantize the latent goal space into a prototype set — and verify the compression preserves the modes and diversity the native problem requires. Collapse to a single behavioral mode (unimodal imitation) is the diagnostic that the compression destroyed what the recast needed to capture.
5. Demonstrate that the recast unlocks a capability the native formulation lacked, at a scale that pre-empts the 'analysis-only' and 'toy-only' critiques: post a clear empirical win over native-formulation baselines on non-trivial benchmarks, ablate that the gain comes from the manufactured-supervision move rather than incidental architecture, and explain any boundary behavior rather than leaving an unexplained degradation that undercuts the generalization claim.

### Selection Basis · When to pick this route

Pick this instantiation when the sequential-decision problem is blocked specifically by absent supervision — no reward signal, no action annotations, or no optimal demonstrations — yet abundant unlabeled or task-agnostic interaction data is available to manufacture targets from. If instead the blocker is competitive or allocation structure (favoring a game/equilibrium recast) or an opaque scoring computation that needs interpretable predictors, a different sibling fits better.

### Differentiation vs. sibling routes

The solvable object this cluster reaches for is supervised learning or autoregressive generative modeling, and its signature sub-move is fabricating the supervision the native problem lacks — relabeling achieved outcomes as targets, or substituting reward/action labels with self-supervised proxies. Contrast cluster 27, which recasts the problem as a differentiable multi-agent game whose Nash equilibrium coincides with the desired ranked decomposition: that cluster engineers competing local objectives and reads off an equilibrium, never manufacturing missing labels and never invoking generative/supervised solvers. Contrast also cluster 0, which keeps the decision-scoring frame intact and enriches it with interpretable cumulative sub-objective predictors embedded directly in the scoring computation, rather than wholesale converting the control problem into generative-sequence training. Cluster 21 is the one where 'no rewards / no action labels / no demos' is converted into 'self-generated labels,' and the recast target is a generative or supervised learner that existing machinery can solve off the shelf.

### Top-Tier vs. Deficient/Reject Gap

The decisive, observable difference is whether a correspondence is proven and whether the new object actually unlocks something. Accepted work pairs the reframe with a load-bearing theorem — the game's equilibrium recovers the ordered components, a near-stationary point extends to a full-problem equilibrium, the objective is submodular so greedy is near-optimal, corrected data provably lowers held-out error versus removal — and then shows the object imports machinery the native formulation blocked: decentralized updates, closed-form attribution computable from a few snapshots, sequence-model scaling, or value-estimator-free supervision. Rejected work typically stops at the reformulation: it wraps an off-the-shelf solver (a variance decomposition, a Shapley estimator, a linear program) around a new input granularity or domain, leaves the reason the object's solution is 'correct' at the level of intuition (an equal-credit split, a frequency definition), or never formally defines the object being solved (an undefined deceptive action, an unspecified threat model). A second concrete tell: accepted reframings delete a previously-mandatory component (an estimator, a retraining loop, a centralized normalization) and verify the promised tractability at the claimed scale, whereas rejected ones add machinery and leave scalability or a load-bearing assumption (an exact algebraic relationship) unexamined.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample is small (five papers) and skewed toward one sub-family — extracting a structured object from a trained system (a computational circuit, a portable task vector, a covariance-eigenvalue reliability score, sparse interpretable latent dimensions) and validating it causally. These papers succeed by demonstrating that the object exists and causally drives behavior, but they remain largely phenomenological: the object is found and probed, not derived from a principle, and they carry no correspondence guarantee or optimality result — several are explicitly noted as showing 'that' the object exists without explaining 'how' or 'why' it must. Oral papers in the same territory go a step further: they derive the reframing from first principles, state the structural condition under which the mapping is valid, and show the reframed object enables a new capability or a provable improvement rather than a measurement. Put plainly, an HC paper convincingly answers 'this object exists and matters'; an Oral paper additionally answers 'here is why solving this object is equivalent to solving the original, and here is what that equivalence buys you.'

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A reframe used only as an evaluation or analysis lens, without a method that posts a clear win, reads as a descriptive benchmark and falls below the novelty bar even when the framing is reusable. Choose a target object class whose mature solvers do NOT need the missing component: supervised likelihood / distribution matching, autoregressive sequence prediction, or an invertible generative prior. Prefer an object whose machinery is self-contained and battle-tested in adjacent fields, so the contribution is the reframing plus the substitution, not the invention of a new solver. 
- **Microsoft card synthesis** · A recast resting on an exact algebraic equivalence (target = exact polynomial of sources) inherits brittle, non-scaling machinery, and its formal guarantees collapse the moment the equivalence is only approximate. Manufacture the missing supervision from data that already exists: retrospectively relabel each achieved outcome as its own optimal target, derive a self-supervised proxy signal (future reachability, inverse dynamics, latent mode), or pre-train a frozen generative prior/world model on cheap unlabeled or task-agnostic interaction. Make the substituted signal load-bearing and faithful — avoid exact-algebraic equivalences that hold only under brittle assumptions, since a substitution that is only approximately valid forfeits the guarantees the recast was meant to import. 
- **Microsoft card synthesis** · Validating the recast only on toy environments, with an unexplained boundary failure such as performance degrading past a certain context or horizon length, directly undercuts the generalization claim the reframe was meant to establish. Make the recast tractable by compressing the continuous, high-dimensional native space into the object's natural representation — tokenize observations/actions into a discrete vocabulary, quantize the latent goal space into a prototype set — and verify the compression preserves the modes and diversity the native problem requires. Collapse to a single behavioral mode (unimodal imitation) is the diagnostic that the compression destroyed what the recast needed to capture. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Retrospectively reassigning each trajectory's target to the outcome it actually reached turns every suboptimal trace into a valid optimal demonstration, collapsing a two-stage estimate-then-improve loop into a single supervised distribution-matching fit. - Discretizing a continuous output space into a token vocabulary lets a standard autoregressive sequence model represent multi-modal behavior that continuous regression would collapse into a single averaged mode.

Reject/Incomplete · - A reframe used only as an evaluation or analysis lens, without a method that posts a clear win, reads as a descriptive benchmark and falls below the novelty bar even when the framing is reusable. - A recast resting on an exact algebraic equivalence (target = exact polynomial of sources) inherits brittle, non-scaling machinery, and its formal guarantees collapse the moment the equivalence is only approximate.

## CMP-C22 · Relax Discrete Search To Continuous · C22

### Tactical pattern

The shared move is to reify a previously hand-engineered design artifact — a network architecture, a training objective, a fine-tuning recipe, an agent/workflow topology, a skill set, or an adaptation strategy — as a first-class search variable inside a single unified, shared-parameter configuration space, then collapse the conventional search-then-retrain hierarchy. Concretely: encode the heterogeneous discrete variants into one parameterization (computation graph, hierarchical genome, weight-sharing supernet, executable-code representation, typed symbolic program, or continuous mask variables), share parameters/weights across all candidates so structure and weights co-optimize in one pass, and frequently make the chosen configuration instance- or context-conditioned (a routing function or learned distribution over configs) rather than a single global point solution. The verbs are "encode-into-one-parameterization, share-weights-across-candidates, jointly-optimize-topology-with-task-loss, condition-config-on-instance" — not merely "relax and optimize." The differentiator from the parent's generic signature is the target (a thing humans used to design by hand) plus the unification artifact that subsumes the discrete variants.

### Corpus provenance

Parent relax_discrete_search_to_continuous. Papers 35, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Name the hand-engineered artifact the field currently treats as fixed scaffolding — the architecture, the objective, the inter-module wiring, the adaptation recipe — and declare it a search variable rather than a designer's prerogative. The reframe itself is part of the contribution (e.g., recasting an undesired output property as an architectural property, or treating fine-tuning placement as searchable). Boundary: if the field already searches this exact artifact with a standard reduction, the act of searching is not novel; you must bring a representational or hierarchy-collapsing insight, not just a new target.
2. Construct a single unified parameterization that subsumes the discrete variants — a graph, genome, weight-sharing supernet, executable-code representation, or symbolic program — chosen so the space is simultaneously expressive (it contains configurations meaningfully different from known ones) and well-conditioned (candidates instantiate stably without numerical pathology). Ground the encoding in a unifying formulation or theory of the component family where possible. Boundary: an ad-hoc combinatorial grid that merely enumerates component swaps reads as 'a known search technique on a new target' and invites a novelty rejection.
3. Collapse the nested search-then-train loop into one joint optimization: share weights across candidates, embed structural decisions as differentiable masks or as early-sequence decisions in a single trajectory, or amortize the search entirely through a learned instance-to-configuration predictor or generator. The goal is that a single pass replaces per-candidate retraining or independent performance estimators. Boundary: when weight-sharing couples configuration choice to a context that changes what each candidate must compute, naive sharing produces a biased surrogate — partition or condition the estimator so performance prediction reflects the right context.
4. Where instance heterogeneity is the real lever, make the configuration instance- or context-conditioned: learn a distribution or routing function over configurations and defer or adapt the final choice at deployment, rather than committing to one global optimum. Boundary: a one-size-fits-all point solution leaves the efficiency and adaptivity gains unrealized and reads as incremental; conversely, per-instance from-scratch search reintroduces the very cost the amortization was meant to remove.
5. Validate with evidence a reviewer cannot reduce to engineering: rediscover a known solution inside the search space as a sanity check, beat strong hand-designed baselines across diverse benchmarks, or surface an emergent/surprising configuration — and position explicitly against the closest amortization, transfer, and compression neighbors. Boundary: single-run numbers, toy-scale settings, efficiency claimed only on a weak proxy, or a missing comparison to the nearest established alternative collapses the whole contribution back to 'we automated X.'

### Selection Basis · When to pick this route

Instantiate the parent as this cluster when the discrete object you want to search is itself a previously hand-engineered design decision (an architecture, objective, recipe, or topology) and many such configurations can plausibly share one parameterization or be predicted from the instance — i.e., the bottleneck is repeated manual design plus per-candidate retraining, not a single one-off combinatorial solve.

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

The separation is visible in four concrete behaviors. First, accepted work isolates and names the single load-bearing structural choice — the encoding, the evaluator partition, the conditioning manifold, the stochastic-relaxation trick — and runs an ablation showing the method collapses to a naive baseline without it; rejected work presents the reformulation as a monolith and never attributes its gains to a specific mechanism. Second, accepted work's relaxation genuinely alters the optimization — collapsing a nested search-then-evaluate loop into one joint trajectory, enabling gradients over structure and parameters together, or learning an instance-conditioned distribution — whereas rejected work frequently leaves a greedy or brute-force core intact behind new notation, so the 'relaxation' reduces to tuning a penalty coefficient or to still-greedy selection. Third, accepted work validates by recovering known hand-designed solutions or Pareto-dominating the established alternatives at non-trivial scale, while rejected work validates on toy or synthetic instances and omits comparison to the very methods its reframing claims to beat. Fourth, accepted work reports multi-seed, ablated evidence, while rejected work commonly rests on single runs with no statistical treatment, leaving reviewers unable to separate a real effect from noise.

### Top-Tier vs. High-Cited Substrate Gap

With only a single high-cited non-Oral paper in this cluster, any HC generalization is necessarily tentative. That said, the lone HC exemplar illustrates the shape of a paper that earns wide citation without reaching Oral: it delivers an immediately reproducible recipe that fills a clean conceptual gap (repurposing a pretrained module as both a state prior and a soft branching heuristic inside classical search) and even supplies a principled criterion for when one role should dominate, but its validation is confined to a single domain and a key architectural limitation — that the 'world model' is only an initial belief state, not a transition model — is downplayed rather than surfaced. Oral papers in this cluster, by contrast, tend to validate the reformulation across multiple datasets or domains, surface and ablate their load-bearing mechanism explicitly, and include a surprising confirmation (rediscovering a known solution, Pareto-dominating all prior remediation) that converts a plausible method into a convincing one. The HC paper's traction came from timeliness and template reusability; the gap to Oral status is breadth of validation and a forthright treatment of the method's structural limits rather than any deficit of impact.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · If deleting your custom representation leaves a textbook search loop (DAG traversal, MDP plus dynamic programming, RL over an action set), reviewers will score the contribution as a known technique applied to a new target. Construct a single unified parameterization that subsumes the discrete variants — a graph, genome, weight-sharing supernet, executable-code representation, or symbolic program — chosen so the space is simultaneously expressive (it contains configurations meaningfully different from known ones) and well-conditioned (candidates instantiate stably without numerical pathology). Ground the encoding in a unifying formulation or theory of the component family where possible. Boundary: an ad-hoc combinatorial grid that merely enumerates component swaps reads as 'a known search technique on a new target' and invites a novelty rejection. 
- **Microsoft card synthesis** · Automating or searching a design artifact is not by itself a contribution; absent a representational or hierarchy-collapsing insight, the work reads as brute-force even when it works. Collapse the nested search-then-train loop into one joint optimization: share weights across candidates, embed structural decisions as differentiable masks or as early-sequence decisions in a single trajectory, or amortize the search entirely through a learned instance-to-configuration predictor or generator. The goal is that a single pass replaces per-candidate retraining or independent performance estimators. Boundary: when weight-sharing couples configuration choice to a context that changes what each candidate must compute, naive sharing produces a biased surrogate — partition or condition the estimator so performance prediction reflects the right context. 
- **Microsoft card synthesis** · Single-run results on toy-scale benchmarks let reviewers dismiss genuine gains as unverified — multi-seed, at-scale validation is the price of entry at a top venue. Where instance heterogeneity is the real lever, make the configuration instance- or context-conditioned: learn a distribution or routing function over configurations and defer or adapt the final choice at deployment, rather than committing to one global optimum. Boundary: a one-size-fits-all point solution leaves the efficiency and adaptivity gains unrealized and reads as incremental; conversely, per-instance from-scratch search reintroduces the very cost the amortization was meant to remove. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Encoding the searched object as a typed symbolic program buys interpretability, warm-starting from known solutions, and cross-domain transfer at once — and rediscovering an established solution inside your own search space is the most disarming validation possible. - Inverting the search direction — growing structure from a minimal seed instead of pruning an over-parameterized supernet — can make the search itself cheaper than a single instance of the thing being searched.

Reject/Incomplete · - If deleting your custom representation leaves a textbook search loop (DAG traversal, MDP plus dynamic programming, RL over an action set), reviewers will score the contribution as a known technique applied to a new target. - Automating or searching a design artifact is not by itself a contribution; absent a representational or hierarchy-collapsing insight, the work reads as brute-force even when it works.

## CMP-C23 · Generative Process Redesign · C23

### Tactical pattern

Reach inside an iterative refinement (diffusion/flow) chain and re-specify one of its conventionally-frozen internal components, then re-derive the chain around the new choice. The objects swapped are concrete: the terminal prior/endpoint (replace isotropic noise with a structured task-adjacent reference bridged by incremental residual transfer), the per-step distribution family (replace the unimodal Gaussian with an adversarial or otherwise expressive multimodal conditional), the noise/solver discretization (choose step sizes and schedule to maximize a likelihood bound), the initial seed (backprop through the frozen chain to optimize it as the sole control variable), the forward noising process (a structure-aware random walk whose convergence theory sets the schedule), or the point along the schedule where the conditioning signal is injected. The swap is licensed by a structural property of the task — small target-reference residual, sequential correlation of outputs, algebraic/geometric structure of the output space, or the seed deterministically fixing the output — rather than by mere "we can vary it." The payoff is almost always collapsing hundreds of steps into a handful, or retargeting a pretrained procedure toward control, distributional sampling, or posterior inference without retraining its backbone.

### Corpus provenance

Parent generative_process_redesign. Papers 14, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Locate a component of the iterative chain that everyone inherits as a fixed default — the terminal prior, the per-step distribution family, the noise/solver schedule, the initial seed, the forward noising kernel, or the point where conditioning is injected — and state precisely why it was fixed (a tractability convenience or an infinitesimal-step-limit assumption, not an actual task constraint). Naming the original justification is what lets you argue it is removable.
2. Identify a structural property of YOUR task that makes the default wasteful or suboptimal: the reference output is informationally adjacent to the target, consecutive outputs correlate, the output space carries algebraic or geometric structure, or the seed deterministically fixes the output. The redesign must be licensed by this property — a swap motivated only by 'this variable can be changed,' with no task-structural reason, reads as arbitrary recombination and is the first thing reviewers discount.
3. Re-derive the chain around the new component choice and produce the load-bearing object — a residual-transfer transition operator, an expressive reverse family, a likelihood-maximizing solver, an inductive distributional-consistency constraint — together with an argument that the redesigned chain still targets the correct distribution. A local heuristic substitution with no derivation showing it does something the prior object provably could not is the most common rejection shape.
4. Benchmark the gain against the STRONGEST existing method that already attacks the same bottleneck — few-step distillation, consistency models, fast solvers — not merely against the un-accelerated chain. Beating only the naive baseline, or omitting the dominant accelerator entirely, is fatal even when the redesign is sound, because the move then looks dominated rather than enabling.
5. Account for every extra artifact or assumption your redesign smuggles in — a separately trained auxiliary network, access to a simulator or dynamics model, added training cost — and show the net gain survives it. A hidden dependency that the claimed efficiency silently relies on collapses the contribution once a reviewer surfaces it, so audit your own pipeline for it before submission.

### Selection Basis · When to pick this route

Pick this cluster when the bottleneck is the cost or rigidity of the refinement chain itself — too many sampling steps, an uninformative starting point that wastes most of the trajectory, or a need for training-free control/conditioning over a frozen backbone — and you can point to a structural property of your task that lets you re-specify one internal component (prior, schedule, seed, per-step distribution, or conditioning point) rather than retrain or re-domain the procedure.

### Differentiation vs. sibling routes

This cluster reaches INSIDE the refinement mechanism and treats its internal degrees of freedom — prior/endpoint, per-step distribution, schedule/solver, seed, forward kernel, conditioning checkpoint — as the free design variables, almost always to chase inference efficiency or training-free retargeting while the output domain stays fixed. That is distinct from cluster 24, which ports the refinement mechanism wholesale to a NEW output domain (direct high-resolution sequential synthesis): there the chain is a transplantable black box adapted to a new data type, whereas here the data type is held constant and the chain's guts are the object of redesign. It is also distinct from cluster 15, which repurposes a pretrained generative model as an external implicit-supervision source for recovering hidden structure in a downstream inference task; cluster 15 uses the model as a tool, while cluster 23 re-engineers the generative procedure's own internal mechanics.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions open by naming the specific conventionally-fixed component they liberate and stating the tacit assumption that kept it fixed, then run an ablation that removes the single redesigned mechanism and shows the result reverts to the standard form — establishing that this component, not something incidental, was the binding constraint. Rejected executions swap the component for a structurally similar alternative but never demonstrate the incumbent's fixed choice was actually limiting anything, so the change reads as a lateral substitution. Accepted papers report a concrete payoff against the strongest incumbent on its hardest benchmark — matching a gold-standard quality score, or an order-of-magnitude reduction in steps or runtime — whereas rejected papers report marginal gains or trade a quality regression for efficiency. Accepted papers isolate one load-bearing change and ablate each added component; rejected papers stack several new modules without per-component ablation, leaving the contribution confounded and unattributable. Finally, accepted papers include the obvious competing efficient method as a baseline, while a recurring rejection trigger is omitting exactly that baseline — the established fast sampler, distillation method, or standard augmentation the redesign must outperform.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited non-oral sample here is sizeable enough (roughly a dozen papers) to compare meaningfully. HC papers typically deliver a strong, immediately usable system whose value is the concrete practitioner gap it closes, and their meta-reviews repeatedly flag the contribution as 'a combination of existing components' or 'incremental' yet accept it for impact and reproducibility. Oral papers add what HC papers usually lack: a principled statement of why the redesigned component is correct — a derived bound, a closed-form construction, convergence or equilibrium theory, or a clean distributional guarantee — that elevates the liberation from a working trick into a transferable principle. Oral papers also tend to validate the reframing as general, spanning conditional and unconditional regimes, multiple tasks, or training-free deployment, rather than demonstrating a single configuration. In short, HC status rewards filling a real gap with a working system; Oral status additionally demands the conceptual or theoretical claim that makes the design defensible beyond its immediate benchmark.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Re-specifying the chain's starting distribution is sound but worthless if a dominant accelerator already reaches one or two steps — failing to beat the strongest fast-sampling alternative dooms the move regardless of its elegance. Identify a structural property of YOUR task that makes the default wasteful or suboptimal: the reference output is informationally adjacent to the target, consecutive outputs correlate, the output space carries algebraic or geometric structure, or the seed deterministically fixes the output. The redesign must be licensed by this property — a swap motivated only by 'this variable can be changed,' with no task-structural reason, reads as arbitrary recombination and is the first thing reviewers discount. 
- **Microsoft card synthesis** · Substituting one in-support approximation for another without theoretical depth or a failure-regime analysis reads as a narrow heuristic swap rather than a contribution. Re-derive the chain around the new component choice and produce the load-bearing object — a residual-transfer transition operator, an expressive reverse family, a likelihood-maximizing solver, an inductive distributional-consistency constraint — together with an argument that the redesigned chain still targets the correct distribution. A local heuristic substitution with no derivation showing it does something the prior object provably could not is the most common rejection shape. 
- **Microsoft card synthesis** · A redesign that silently depends on an extra artifact — access to a simulator/dynamics model, or a separately trained auxiliary network — has its claimed efficiency cancelled by the hidden cost once a reviewer surfaces it. Benchmark the gain against the STRONGEST existing method that already attacks the same bottleneck — few-step distillation, consistency models, fast solvers — not merely against the un-accelerated chain. Beating only the naive baseline, or omitting the dominant accelerator entirely, is fatal even when the redesign is sound, because the move then looks dominated rather than enabling. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - The terminal prior of a refinement chain is a free design variable — anchoring it at a structured, task-adjacent reference rather than pure noise geometrically shortens the trajectory and cuts the step count by an order of magnitude. - The per-step unimodal distribution is only valid in the infinitesimal-step limit; replacing it with an expressive multimodal conditional lets the chain take large steps and reach few-step inference without sacrificing coverage.

Reject/Incomplete · - Re-specifying the chain's starting distribution is sound but worthless if a dominant accelerator already reaches one or two steps — failing to beat the strongest fast-sampling alternative dooms the move regardless of its elegance. - Substituting one in-support approximation for another without theoretical depth or a failure-regime analysis reads as a narrow heuristic swap rather than a contribution.

## CMP-C24 · Generative Process Redesign · C24

### Tactical pattern

The shared move is to hold an iterative-refinement generative backbone (diffusion, flow-matching, masked-token, or coarse-to-fine autoregressive prediction) fixed and treat its conditioning interface or operating representation space as the free variable. Concretely, papers do one of three things: change what the procedure conditions on (replace categorical labels with masked surrounding context, a differentiable measured-response objective, a self-supervised feature vector, or pinned start/end states); change how the condition enters (swap one-way frozen injection for bidirectional co-evolving dual streams, route conditioning across spatial regions and refinement stages, restrict the signal to an interval of steps, or partition it by functional subcomponent); or move refinement out of raw output space into a redesigned latent space (disentangled, contrastive, periodic-parameter, or SSL-feature). The condition and the latent are promoted to first-class design surfaces instead of inherited defaults. The payoff claimed is controllability, annotation-free conditioning, cross-step coherence, or inference efficiency — won by re-engineering the interface rather than retraining the backbone from scratch.

### Corpus provenance

Parent generative_process_redesign. Papers 46, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Name the conditioning interface or operating space your iterative generator treats as fixed: what it conditions on, how that signal is injected, or which space refinement happens in. State the inherited default explicitly (a categorical label, a uniform one-way injection, raw-output-space refinement) and identify the specific failure that default forces — lost diversity, weak control, compounding error, or unusable data. The bottleneck must live in the interface, not in the backbone's raw generative capacity, which you keep.
2. Reframe the fixed interface as a free variable by surfacing a structural equivalence the field overlooked: the condition need not be a hand-specified label (surrounding context, a measured response, or a learned feature can carry the same information), the injection need not be uniform or static (it can co-evolve, route, or activate selectively), or refinement need not occur in raw space (a learned latent can make the target structure tractable). Boundary: the equivalence must genuinely supply the needed information — bolting on a fancier encoder that does not change what is representable is recombination, not reframing.
3. Redesign exactly one interface while holding the backbone architecture, training objective, data, and compute fixed, so the new conditioning pathway or latent space is the only moving part. Resist the urge to bundle two interface changes at once; if you must, design the experiment so each is separately attributable. The single-variable discipline is what later lets you prove the move is load-bearing.
4. Demonstrate the redesign is the binding constraint: ablate the new interface against the default and show the gain collapses without it, and rule out confounds by checking that scale, data volume, or a borrowed stronger encoder cannot alone explain the result. If removing the interface leaves only a marginal gap, or if data/compute could account for the gain, the move is not yet established and reviewers will read it as a lateral swap.
5. Show the redesign preserves or improves primary output fidelity while unlocking the new capability — controllability, coherence, annotation-free conditioning, or speed. Boundary: a redesign that buys efficiency or control at a clear cost to output quality relative to the strongest incumbent reads as a wash; the durable contribution is the interface that adds a capability without surrendering fidelity, ideally reusable across backbones and domains.

### Selection Basis · When to pick this route

Pick this when the bottleneck sits in the conditioning pathway or the space the generator operates in — the backbone already produces good unconditional or loosely-conditioned samples, but the control signal is mis-specified, injected the wrong way, or the procedure runs in a space that makes your target structure hard to express. If instead you need the model as a measurement instrument to surface latent structure, or you need a dedicated encoder that strips attributes to a neutral reference, a sibling tactic fits better.

### Differentiation vs. sibling routes

Cluster 24's free variable is the conditioning interface and the latent/representation space of an iterative generative backbone that you deliberately keep and re-engineer — what the procedure conditions on, how the condition enters, and which space refinement runs in. This contrasts sharply with sibling cluster 15, which leaves the generative procedure intact and instead repurposes a frozen pretrained generative model as an implicit supervision source or probe to recover hidden domain structure; there the model is queried as a measurement instrument and the deliverable is discovered structure, not a better-controlled generator. It also differs from sibling cluster 23, whose tactic is a specific encoder-to-reference-average architecture that maps per-unit local representations to a multi-source average to strip source-specific attributes for one-shot many-to-many transfer; cluster 24 does not commit to that fixed disentangle-by-averaging recipe and is broader, centering on redesigning the what/how/where of conditioning rather than on a single attribute-stripping encoder.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions open by naming the specific conventionally-fixed component they liberate and stating the tacit assumption that kept it fixed, then run an ablation that removes the single redesigned mechanism and shows the result reverts to the standard form — establishing that this component, not something incidental, was the binding constraint. Rejected executions swap the component for a structurally similar alternative but never demonstrate the incumbent's fixed choice was actually limiting anything, so the change reads as a lateral substitution. Accepted papers report a concrete payoff against the strongest incumbent on its hardest benchmark — matching a gold-standard quality score, or an order-of-magnitude reduction in steps or runtime — whereas rejected papers report marginal gains or trade a quality regression for efficiency. Accepted papers isolate one load-bearing change and ablate each added component; rejected papers stack several new modules without per-component ablation, leaving the contribution confounded and unattributable. Finally, accepted papers include the obvious competing efficient method as a baseline, while a recurring rejection trigger is omitting exactly that baseline — the established fast sampler, distillation method, or standard augmentation the redesign must outperform.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited non-oral sample here is sizeable enough (roughly a dozen papers) to compare meaningfully. HC papers typically deliver a strong, immediately usable system whose value is the concrete practitioner gap it closes, and their meta-reviews repeatedly flag the contribution as 'a combination of existing components' or 'incremental' yet accept it for impact and reproducibility. Oral papers add what HC papers usually lack: a principled statement of why the redesigned component is correct — a derived bound, a closed-form construction, convergence or equilibrium theory, or a clean distributional guarantee — that elevates the liberation from a working trick into a transferable principle. Oral papers also tend to validate the reframing as general, spanning conditional and unconditional regimes, multiple tasks, or training-free deployment, rather than demonstrating a single configuration. In short, HC status rewards filling a real gap with a working system; Oral status additionally demands the conceptual or theoretical claim that makes the design defensible beyond its immediate benchmark.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Eliminating two inherited bottlenecks at once is only compelling if the combined system clearly beats systems that removed each in isolation; marginal gains plus a regression in primary quality read as recombination, not a new method. Reframe the fixed interface as a free variable by surfacing a structural equivalence the field overlooked: the condition need not be a hand-specified label (surrounding context, a measured response, or a learned feature can carry the same information), the injection need not be uniform or static (it can co-evolve, route, or activate selectively), or refinement need not occur in raw space (a learned latent can make the target structure tractable). Boundary: the equivalence must genuinely supply the needed information — bolting on a fancier encoder that does not change what is representable is recombination, not reframing. 
- **Microsoft card synthesis** · Swapping the conditioning encoder for a more powerful one is not a new model class if the output quality still trails incumbents and the encoder's advantage is never ablated against the prior encoder under matched conditions. Redesign exactly one interface while holding the backbone architecture, training objective, data, and compute fixed, so the new conditioning pathway or latent space is the only moving part. Resist the urge to bundle two interface changes at once; if you must, design the experiment so each is separately attributable. The single-variable discipline is what later lets you prove the move is load-bearing. 
- **Microsoft card synthesis** · A controllable pipeline assembled from frozen pretrained modules needs an ablation proving that the new control surface — not the off-the-shelf components — drives the gain, or it collapses into prior synthetic-data and adapter work. Demonstrate the redesign is the binding constraint: ablate the new interface against the default and show the gain collapses without it, and rule out confounds by checking that scale, data volume, or a borrowed stronger encoder cannot alone explain the result. If removing the interface leaves only a marginal gap, or if data/compute could account for the gain, the move is not yet established and reviewers will read it as a lateral swap. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - A generative procedure's conditioning interface is signal-agnostic: any differentiable objective — a measured response, a self-supervised feature, masked context — can replace the semantic label, turning the generator into a probe or an annotation-free conditional model. - A conditioning signal applied uniformly across refinement steps is the wrong abstraction; each stage plays a distinct generative role, so the highest-yield move is often to restrict or reshape the signal to the stages where it actually helps.

Reject/Incomplete · - Eliminating two inherited bottlenecks at once is only compelling if the combined system clearly beats systems that removed each in isolation; marginal gains plus a regression in primary quality read as recombination, not a new method. - Swapping the conditioning encoder for a more powerful one is not a new model class if the output quality still trails incumbents and the encoder's advantage is never ablated against the prior encoder under matched conditions.

## CMP-C25 · Decompose And Delegate · C25

### Tactical pattern

Have the learned model emit a structured, machine-checkable intermediate artifact at the decomposition boundary — an executable program, a formal domain/world model, a relational-or-constraint graph, a concrete state waypoint, an interleaved reason-act/tool-call trace, or a typed inter-agent deliverable — in place of a final answer, then route that artifact to a sound solver (interpreter, classical planner, constraint solver, MCTS/RL optimizer) or back through the model's own verify-and-revise loop. The load-bearing move is closing the loop with the solver's verifiable output — execution results, validator verdicts, behavioral consensus across independently sampled candidates, or terminal-answer confidence — and using that signal for credit assignment, candidate selection, or in-place correction applied DURING construction rather than only post-hoc. The learned component is confined to extraction, enrichment, planning, and interfacing; structured or symbolic resolution is offloaded to the component that handles it exactly. The recurring innovation is converting the intermediate representation from advisory output into a load-bearing object that something downstream can mechanically check.

### Corpus provenance

Parent decompose_and_delegate. Papers 42, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Identify which sub-problem the learned model handles unreliably and which a sound solver handles exactly — combinatorial search, precise computation, structural path-finding over a formal space, or pinpoint localization within a large corpus. Frame this as a responsibility boundary between comparative advantages, not a capability gap to be trained away. If you cannot name a structurally distinct bottleneck and instead merely chain several generic agents, the decomposition will read as incremental assembly of off-the-shelf parts.
2. Design the intermediate artifact that crosses this boundary to be inspectable and machine-checkable — typed and schema-conforming, executable, or formally verifiable — so the handoff carries an object a solver can consume, not free-form prose the next stage merely reads. An advisory plan with no verification closure leaves the artifact non-load-bearing and collapses the contribution to ordinary sampling-plus-filtering. The representation should align with the form the task's own specification or examples already use, so each piece is independently checkable.
3. Route the artifact to the matched solver (or to the model's own critique loop) and close the loop with the solver's verifiable output: execution results, validator verdicts, behavioral consensus among independently sampled candidates, or terminal-answer confidence. Apply this feedback mid-construction so it can assign credit to individual sub-decisions, select among candidates, or trigger in-place correction — not only filter complete outputs after the fact. Where self-generated evaluation signals are known to be unreliable, substitute an external or consensus-based oracle rather than trusting the model to grade itself.
4. Ablate the verification-feedback step to prove it is load-bearing: demonstrate that removing it returns performance to the undecomposed baseline. Guard against the confound where apparent gains actually come from extra training data, more epochs, or the base model's pre-existing knowledge — isolate the structure's marginal contribution explicitly, or reviewers will discount the gains as unattributable.
5. Account for the cost the delegation introduces — solver latency, multiplied model calls, or the quality of any pipeline that supplies the artifact's supervision — and validate beyond toy instances. An unexamined NP-hard solver cost, an unvalidated data-generation or retrieval component, or an elicitation scheme tuned to a single benchmark will sink an otherwise elegant decomposition. State the disclosure honestly when the loop depends on a privileged signal (e.g., available test cases) that real deployments lack.

### Selection Basis · When to pick this route

Instantiate the methodology as this tactic when the unreliable sub-problem has a sound external solver or a mechanically checkable oracle available — an interpreter, classical planner, constraint solver, search/RL routine, or executable test suite — and the learned model can emit a structured artifact that the solver consumes and returns verifiable feedback on. The signal is "I can name a checker that grades the intermediate object," not just "I can split the task into stages."

### Differentiation vs. sibling routes

Singleton under parent methodology — no sibling clusters exist.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions identify one load-bearing mechanism and demonstrate with ablation that removing it collapses the method to a specifically named prior baseline, with the drop quantified; rejected executions present a multi-stage pipeline of pre-existing agents and cannot point to any component whose removal would separate them from earlier decomposition work. Accepted papers ground every handoff in a typed, verifiable intermediate artifact that a sound mechanism can check, whereas rejected papers tend to pass unstructured outputs and leave error propagation unanalyzed. Accepted work diagnoses the baseline failure as a concrete structural cause (incentive misalignment, error propagation across a hierarchy, notation entanglement, unreliable self-evaluation) and aims the mechanism at that cause; rejected work imposes decomposition by intuition and often tailors its routing and prompts to a single benchmark. Accepted papers also report the cost of the added structure and show transfer across domains, while rejected ones omit efficiency analysis and offer only single-dataset numbers. Finally, accepted methods clear a fair comparison against unified end-to-end baselines, whereas several rejected ones beat that baseline only marginally, undercutting the premise that delegation was needed at all.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited-but-not-Oral sample here is moderate (roughly a dozen papers), enough to read a pattern. HC papers tend to win on timing and adoptability: they are the first to demonstrate that a delegation or self-correction pattern is possible, crystallize a paradigm, and ship a broadly reusable framework — yet their core machinery is frequently a combination of established parts, and reviewers explicitly call the underlying framework 'incremental' or 'limited in technical novelty' while still accepting it for filling a real gap. Oral papers add to the practical system a non-obvious mechanistic diagnosis of why prior decompositions fail plus a mechanism that provably or rigorously-measurably addresses it — often a formal result (an exponential representational-blowup proof, a transition-model equivalence, a by-construction validity guarantee) or a single sharply isolated mechanism backed by collapse-on-ablation evidence. In short, HC status rewards being first and immediately buildable; graduating to Oral additionally requires a depth move — a named structural insight and a targeted, validated mechanism — that makes the contribution defensible beyond its utility.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A decomposition that merely chains off-the-shelf agents or engines, with no single component demonstrated to be both novel and load-bearing, reads as engineering assembly rather than a contribution. Design the intermediate artifact that crosses this boundary to be inspectable and machine-checkable — typed and schema-conforming, executable, or formally verifiable — so the handoff carries an object a solver can consume, not free-form prose the next stage merely reads. An advisory plan with no verification closure leaves the artifact non-load-bearing and collapses the contribution to ordinary sampling-plus-filtering. The representation should align with the form the task's own specification or examples already use, so each piece is independently checkable. 
- **Microsoft card synthesis** · If the 'key' prompt or elicitation scheme is tuned to one benchmark and not validated across settings, reviewers treat it as a dataset-specific hack instead of a transferable mechanism. Route the artifact to the matched solver (or to the model's own critique loop) and close the loop with the solver's verifiable output: execution results, validator verdicts, behavioral consensus among independently sampled candidates, or terminal-answer confidence. Apply this feedback mid-construction so it can assign credit to individual sub-decisions, select among candidates, or trigger in-place correction — not only filter complete outputs after the fact. Where self-generated evaluation signals are known to be unreliable, substitute an external or consensus-based oracle rather than trusting the model to grade itself. 
- **Microsoft card synthesis** · Delegating a sub-problem to a sound but costly solver (NP-hard search, materialized intermediate state) sinks the contribution when latency and scalability are left unexamined. Ablate the verification-feedback step to prove it is load-bearing: demonstrate that removing it returns performance to the undecomposed baseline. Guard against the confound where apparent gains actually come from extra training data, more epochs, or the base model's pre-existing knowledge — isolate the structure's marginal contribution explicitly, or reviewers will discount the gains as unattributable. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Using the same generative mechanism both to produce candidate intermediate states and to score them eliminates the need for a separately trained evaluation oracle — viable precisely when self-scoring is reliable enough to steer a search. - Interleaving deliberation steps and external-query steps within a single output trajectory (rather than running them as separate streams) creates the feedback loop that grounds each reasoning step and suppresses unsupported conclusions.

Reject/Incomplete · - A decomposition that merely chains off-the-shelf agents or engines, with no single component demonstrated to be both novel and load-bearing, reads as engineering assembly rather than a contribution. - If the 'key' prompt or elicitation scheme is tuned to one benchmark and not validated across settings, reviewers treat it as a dataset-specific hack instead of a transferable mechanism.

## CMP-C26 · Self Supervised Signal Engineering · C26

### Tactical pattern

This cluster manufactures a comparative or scalar reward signal — pairwise preference pairs, typed dense rewards, or quality scores — from a non-human source, then optimizes the target model against it with a contrastive/preference objective (DPO-style ranking, reward-model backprop, or score-conditioning) rather than label-fitting. The recurring moves are concrete: extract preference pairs from structures that already encode an ordering (pruned search-tree branches as dispreferred against the surviving path, the policy's own internal output scores, strong-versus-weak model contrasts, execution-verified versus failed trajectories); re-granularize the comparison to match where credit assignment fails (a single end-of-sequence scalar → step-level or error-typed signals); and convert noisy absolute scores into reliable relative orderings via pairwise ranking loss. The signal source is a learned reward model, an AI/oracle judge, or the policy itself, and the optimization treats the comparison — not a point label — as the unit of supervision. Several entries push further by embedding the preference signal into the model's native training objective so alignment becomes a special case of pretraining rather than a grafted-on correction.

### Corpus provenance

Parent self_supervised_signal_engineering. Papers 19, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Diagnose the missing supervision as comparative rather than categorical: confirm you can rank or score outputs by quality even though you cannot assign each a single ground-truth label. If the real gap is just 'no labels,' a pseudo-label-and-filter loop fits better; reserve this tactic for when a preference ordering or reward score is the natural unit of signal. Resist stopping at a benchmark or dataset that merely measures the gap — the signal must be built to be consumed by an optimizer.
2. Locate a non-human source that already encodes the comparison and harvest it: pruned branches of a search tree as dispreferred against the surviving path, the policy's own internal output scores, a strong-versus-weak model contrast, or execution-verified versus failed trajectories. Prefer sources whose orderings are in-distribution for the model being trained; externally curated or stronger-model labels are not automatically superior and can underperform self-generated in-distribution comparisons.
3. Set the comparison granularity to match where credit assignment fails. When a single end-of-output scalar cannot localize which step or which quality dimension caused the failure, decompose into step-level or error-typed signals so the gradient points at the responsible locus. Construct each pair to differ minimally — ideally at exactly one faulty transition sharing an otherwise-correct prefix — so the contrast isolates the error instead of confounding it with unrelated variation.
4. Optimize the target against the manufactured signal with a contrastive/preference objective, score-conditioning, or distillation — not plain label-fitting. Where possible, reformulate the alignment objective inside the model's own native training loss rather than grafting a foreign objective across structurally different model families, which silently introduces an approximation gap. Changing only the granularity or only the label source of an off-the-shelf objective, with no such reformulation, is precisely what reviewers read as incremental.
5. Demonstrate that the gain is attributable to the preference structure itself, not merely to extra fine-tuning or incidental properties of the source. Ablate against self-improvement and same-compute baselines, and close the loop to the end-goal metric rather than reporting only reward-model accuracy. Bundle the move with a payoff a bare substitution cannot claim — a removed approximation, a capability previously assumed impossible, or a newly-surfaced failure axis.

### Selection Basis · When to pick this route

Pick this when the missing supervision is naturally comparative — you can say output A is better than B, or assign each output a quality score — rather than a single correct label, and you have a contrastive/preference objective ready to consume that ordering. Choose it especially when credit assignment is the pain point, because a holistic end-of-output scalar cannot localize which step or quality dimension failed.

### Differentiation vs. sibling routes

Both this cluster and cluster 8 manufacture supervision in a self-referential loop, but they differ in the type of signal and the machinery that consumes it. Cluster 8 assigns provisional point labels to unlabeled outputs, applies an adaptive confidence cutoff to filter which labels to retain, and retrains a producer/evaluator pair on the filtered set each round — its engineering lives in the filter and the iteration schedule. This cluster instead manufactures a relative preference or scalar reward (pairwise pairs, typed dense rewards, internal output scores, tree-search orderings) and optimizes the target with a contrastive/preference objective rather than label-fitting; its engineering lives in how the comparison is sourced and granularized. It also diverges sharply from cluster 7, whose tactic stabilizes optimizer dynamics, initialization, and premature convergence for low-data adaptation and involves no preference or reward signal at all.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions pair the manufactured signal with a mechanistic diagnosis that names the exact quantity the proxy must correct and an explicit curation stage whose removal is shown to break the method; rejected ones run a generate-then-train loop without isolating why the naive signal fails or ablating the filter. Accepted papers convert noisy self-generated estimates into a robust form — pairwise orderings, conditioning variables, or bounded distributional statistics — and back the proxy with a closed-form bound, a scaling law, or an intervention experiment that re-engages or perturbs the signal; rejected papers use the raw signal and defend it with correlation under assumptions (calibration, monotonic improvement, stable sequential self-updating) that reviewers flag as unmet. Accepted papers also run against the specific baseline that would otherwise attribute the gain to extra training or compute and report results under the realistic regime (shifting streams, small batches, held-out domains), whereas rejected papers use artificial setups, omit that isolating baseline, or demonstrate only an intermediate property such as diversity or a new metric without the comparison on the downstream objective. Finally, accepted papers establish a sharp delta from the closest cooperative/self-training/preference prior art, while rejected ones are collapsed by reviewers into 'swap component X.'

### Top-Tier vs. High-Cited Substrate Gap

The HC sample here is moderate (~16 papers) and fairly informative. HC papers earn their citations by shipping an immediately reusable artifact — a drop-in test-time objective, a synthetic-data or self-curation pipeline, a preference dataset or learned reward model — and reviewers frequently note 'limited novelty' or 'direct transfer' yet accept them for filling a high-visibility practical gap. What graduates a paper to Oral is the addition of transferable structural knowledge layered on top of the working trick: a named metric, a stability criterion, a closed-form bound or scaling law, a causal intervention, or a mechanistic decomposition that reframes the problem. Observably, HC contributions optimize the *what* of a known recipe — substituting a higher-fidelity generator into an existing pipeline, assembling a larger or more authentic preference corpus, distilling a synthetic-trained teacher — while Orals derive and validate a *why* (a proof, decomposition, or intervention) that outlives the specific artifact and changes how the community trains or evaluates. The same self-generated-signal move that reads as 'solid engineering' for an HC paper becomes Oral-grade when it is accompanied by a guarantee or a counterintuitive characterized failure mode.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Swapping the preference-label source (human → AI judge, offline → online) without showing the swap unlocks a behavior previously unreachable reads as a one-component substitution and draws novelty rejections. Locate a non-human source that already encodes the comparison and harvest it: pruned branches of a search tree as dispreferred against the surviving path, the policy's own internal output scores, a strong-versus-weak model contrast, or execution-verified versus failed trajectories. Prefer sources whose orderings are in-distribution for the model being trained; externally curated or stronger-model labels are not automatically superior and can underperform self-generated in-distribution comparisons. 
- **Microsoft card synthesis** · Stopping at the preference dataset, benchmark, or reward model without demonstrating the downstream optimization it is meant to feed leaves the contribution looking like infrastructure rather than method. Set the comparison granularity to match where credit assignment fails. When a single end-of-output scalar cannot localize which step or which quality dimension caused the failure, decompose into step-level or error-typed signals so the gradient points at the responsible locus. Construct each pair to differ minimally — ideally at exactly one faulty transition sharing an otherwise-correct prefix — so the contrast isolates the error instead of confounding it with unrelated variation. 
- **Microsoft card synthesis** · Changing only the granularity of an established contrastive objective (response-level → step-level) is judged incremental unless paired with a clearly demonstrated practical unlock. Optimize the target against the manufactured signal with a contrastive/preference objective, score-conditioning, or distillation — not plain label-fitting. Where possible, reformulate the alignment objective inside the model's own native training loss rather than grafting a foreign objective across structurally different model families, which silently introduces an approximation gap. Changing only the granularity or only the label source of an off-the-shelf objective, with no such reformulation, is precisely what reviewers read as incremental. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Embedding the preference signal into the primary training objective beats post-hoc correction, because behaviors entrenched during primary training cost more to unlearn than to never learn — alignment at training time achieves what a later correction stage structurally cannot. - Reformulating preference alignment inside the model's own native pretraining loss eliminates the approximation gap that appears when an objective designed for one model family is ported to a structurally different one.

Reject/Incomplete · - Swapping the preference-label source (human → AI judge, offline → online) without showing the swap unlocks a behavior previously unreachable reads as a one-component substitution and draws novelty rejections. - Stopping at the preference dataset, benchmark, or reward model without demonstrating the downstream optimization it is meant to feed leaves the contribution looking like infrastructure rather than method.

## CMP-C27 · Reframe As Solvable Object · C27

### Tactical pattern

This cluster takes a problem that is intractable or ill-posed in its native form and re-casts it as an explicit multi-agent game: it names the players, writes per-agent utility functions and strategy spaces, and designates a solution concept (Nash, Stackelberg, quantal-response, team/correlated equilibrium) whose fixed point is engineered to coincide with the target quantity — ordered eigenvectors, an alignment policy, a content-allocation, a robust defense. The signature design move is shaping the payoffs so the desired answer is the UNIQUE equilibrium: asymmetric/hierarchical overlap penalties that break rotation symmetry, softmax-over-similarity allocations that pin equilibrium multiplicity to a geometric constraint, or a distribution over interpolation coefficients that fixes convention alignment. Computation is then handed to mature game-solving machinery — no-regret/regret-minimization dynamics, best-response iteration, decoupled gradient ascent on local utilities, dual-variable/KKT recovery, or complexity reductions — accompanied by a convergence, polynomial-time, or hardness guarantee. The contribution is the proven correspondence "equilibrium = target" plus a working solver, not the relabeling alone.

### Corpus provenance

Parent reframe_as_solvable_object. Papers 17, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Identify the quantity you actually want to compute and the set of agents whose competing or cooperating interests can express it; name every player and its objective explicitly. The reject-grade shortcut is leaving the central agent or its behavior described only informally ("the agent does X"), so neither reviewers nor the solver can tell what the equilibrium is selecting for.
2. Construct per-agent utility functions and strategy spaces so the structure you care about is encoded in the payoffs themselves rather than bolted on afterward. The load-bearing choice is making the desired solution the UNIQUE fixed point — e.g., asymmetric or hierarchical penalty terms that break a symmetry a joint objective cannot, or a payoff geometry that ties equilibrium existence and multiplicity to one architectural constraint.
3. Designate a solution concept and PROVE the correspondence: an equilibrium of your constructed game equals the target solution. If you must introduce a new equilibrium concept, you owe both a necessity argument (why a standard concept provably fails) and a tractability argument; proposing a novel concept without either reads as ungrounded and invites rejection.
4. Map equilibrium computation onto existing game-solving machinery — regret-minimization/no-regret dynamics, best-response iteration, decoupled gradient updates, dual-variable recovery, or a reduction to a known hard fixed-point problem — and attach a guarantee (convergence, polynomial bound, or matching hardness). Merely claiming a structural condition 'buys' tractability without showing the resulting solver is competitive or runs at relevant scale draws lukewarm, low-excitement reviews.
5. Validate that the equilibrium is the RIGHT object against the native problem (recovered components at scale, tournament wins versus experts, pre-deployment audit predictions), and formally operationalize your success metric BEFORE measuring. Benchmarking a redesigned payoff while leaving the target property (what counts as 'cooperation', 'success', 'misdirection') undefined cannot demonstrate that the reframing bought anything.

### Selection Basis · When to pick this route

Pick this instantiation when the problem can be endowed with multiple interacting decision-makers whose competing or cooperating incentives — and a stable fixed point among them — naturally express the quantity you want to compute, and when mature equilibrium-solving machinery (regret minimization, best response, complexity reductions) already exists to exploit.

### Differentiation vs. sibling routes

Where sibling cluster 0 reframes by engineering a single learned decision-scoring function over interpretable auxiliary predictors — keeping one decision-maker and treating the reframing as objective design via a learned aggregation — this cluster instantiates the parent's \"game/equilibrium\" branch: it introduces MULTIPLE strategic agents and an explicit equilibrium solution concept, so the solvable object is a fixed point among competing or cooperating utilities rather than a forward-looking scoring function. And where cluster 21 ports a generative iterated-transmission / emergent-language framework into an architecture, this cluster ports the apparatus of game theory specifically — players, payoffs, equilibria, regret dynamics, complexity reductions. The distinguishing artifact is a proof that an equilibrium of a deliberately constructed game equals the target solution (plus the solver that reaches it), which neither sibling produces.

### Top-Tier vs. Deficient/Reject Gap

The decisive, observable difference is whether a correspondence is proven and whether the new object actually unlocks something. Accepted work pairs the reframe with a load-bearing theorem — the game's equilibrium recovers the ordered components, a near-stationary point extends to a full-problem equilibrium, the objective is submodular so greedy is near-optimal, corrected data provably lowers held-out error versus removal — and then shows the object imports machinery the native formulation blocked: decentralized updates, closed-form attribution computable from a few snapshots, sequence-model scaling, or value-estimator-free supervision. Rejected work typically stops at the reformulation: it wraps an off-the-shelf solver (a variance decomposition, a Shapley estimator, a linear program) around a new input granularity or domain, leaves the reason the object's solution is 'correct' at the level of intuition (an equal-credit split, a frequency definition), or never formally defines the object being solved (an undefined deceptive action, an unspecified threat model). A second concrete tell: accepted reframings delete a previously-mandatory component (an estimator, a retraining loop, a centralized normalization) and verify the promised tractability at the claimed scale, whereas rejected ones add machinery and leave scalability or a load-bearing assumption (an exact algebraic relationship) unexamined.

### Top-Tier vs. High-Cited Substrate Gap

The HC sample is small (five papers) and skewed toward one sub-family — extracting a structured object from a trained system (a computational circuit, a portable task vector, a covariance-eigenvalue reliability score, sparse interpretable latent dimensions) and validating it causally. These papers succeed by demonstrating that the object exists and causally drives behavior, but they remain largely phenomenological: the object is found and probed, not derived from a principle, and they carry no correspondence guarantee or optimality result — several are explicitly noted as showing 'that' the object exists without explaining 'how' or 'why' it must. Oral papers in the same territory go a step further: they derive the reframing from first principles, state the structural condition under which the mapping is valid, and show the reframed object enables a new capability or a provable improvement rather than a measurement. Put plainly, an HC paper convincingly answers 'this object exists and matters'; an Oral paper additionally answers 'here is why solving this object is equivalent to solving the original, and here is what that equivalence buys you.'

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Naming a game-theoretic behavior is not defining it — if the central concept is never formalized, reviewers cannot tell what the equilibrium selects for and pervasive confusion sinks the paper. Construct per-agent utility functions and strategy spaces so the structure you care about is encoded in the payoffs themselves rather than bolted on afterward. The load-bearing choice is making the desired solution the UNIQUE fixed point — e.g., asymmetric or hierarchical penalty terms that break a symmetry a joint objective cannot, or a payoff geometry that ties equilibrium existence and multiplicity to one architectural constraint. 
- **Microsoft card synthesis** · Redesigning a payoff to be general-sum does not by itself yield a valid benchmark; without a precise operationalization of the property you now claim to measure, high scores fail to separate the target behavior from artifacts of the reward change. Designate a solution concept and PROVE the correspondence: an equilibrium of your constructed game equals the target solution. If you must introduce a new equilibrium concept, you owe both a necessity argument (why a standard concept provably fails) and a tractability argument; proposing a novel concept without either reads as ungrounded and invites rejection. 
- **Microsoft card synthesis** · Introducing a new equilibrium concept demands a necessity-and-tractability argument — a novel concept that is computationally intensive and missing comparisons to existing frameworks reads as unmotivated. Map equilibrium computation onto existing game-solving machinery — regret-minimization/no-regret dynamics, best-response iteration, decoupled gradient updates, dual-variable recovery, or a reduction to a known hard fixed-point problem — and attach a guarantee (convergence, polynomial bound, or matching hardness). Merely claiming a structural condition 'buys' tractability without showing the resulting solver is competitive or runs at relevant scale draws lukewarm, low-excitement reviews. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - The highest-yield move is engineering the payoffs so the desired answer is the UNIQUE equilibrium — an asymmetric or hierarchical penalty that breaks a symmetry a rotation-invariant joint objective structurally cannot. - A formal convergence guarantee need not hold in your exact setting to be valuable: a regret-minimizer proven only for two-player zero-sum can still transfer empirically to mixed-motive multiplayer if you validate against strong real opponents.

Reject/Incomplete · - Naming a game-theoretic behavior is not defining it — if the central concept is never formalized, reviewers cannot tell what the equilibrium selects for and pervasive confusion sinks the paper. - Redesigning a payoff to be general-sum does not by itself yield a valid benchmark; without a precise operationalization of the property you now claim to measure, high scores fail to separate the target behavior from artifacts of the reward change.

## CMP-C28 · Assumption Audit And Pivot · C28

### Tactical pattern

Within a distributed, federated, decentralized, or multi-agent iterative-optimization protocol, this cluster locates a structural assumption about the protocol's architecture — that local update steps are pure drift to be capped, that the adaptive/correction mechanism must reside at the worker, that computation and communication events must be coupled or synchronized, that participant contributions must be hard-clipped, or that step-sizes need problem-specific constants — and pivots it. The pivot takes a few concrete forms: relabel the supposedly-harmful quantity as a resource (more local steps become per-node variance reduction rather than drift amplification); relocate a mechanism to a different node (move adaptive step-size and second-moment accumulation to the aggregation server, fed by pooled increments); decouple two operations modeled as one (treat compute and gossip as separate random clocks); or swap a hard operator for a smooth/structural surrogate (truncation → smooth scaling with residual correction). The authors then re-derive convergence or sample–communication complexity bounds for the pivoted protocol under the realistic system conditions the field cares about — data heterogeneity, partial/intermittent/asynchronous participation, compression or privacy constraints — and where possible match a lower bound or expose a qualitatively new regime (e.g., increasing local steps shrinks the irreducible adversarial error floor, or two costs thought to sit on a Pareto frontier decouple).

### Corpus provenance

Parent assumption_audit_and_pivot. Papers 16, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Name the load-bearing structural assumption inside the protocol — the implicit belief about WHERE a mechanism must live (worker vs. coordinator), whether a quantity (local steps, staleness, gossip rounds) is pure overhead, or that two operations must co-occur. Make it explicit and state precisely what it costs in the current analysis, so the pivot has a concrete target rather than a vibe.
2. Pivot the assumption with a single sharp reframing: relabel the 'harm' as a resource, relocate the mechanism to a different node, decouple two coupled operations, or replace a hard operator with a smooth or structural surrogate. Compress the move to one sentence ('local steps reduce variance rather than amplify drift'). Boundary: if the move merely unions two known primitives without a stated mechanism for their synergy, it will read as amalgamation, not a pivot.
3. Re-derive the convergence or complexity guarantee under BOTH the pivoted assumption and the realistic system conditions the field actually deploys — heterogeneity, partial/asynchronous participation, compression, privacy. Boundary: re-deriving only inside a sanitized regime (quadratic loss, no round-majority adversary, bounded magnitudes) assumes the hard case away and yields a result reviewers dismiss as expected and easy.
4. Make the reframing demonstrably load-bearing — verify the new guarantee is produced BY the pivot, not merely decorated with it. Tie a tight upper bound to a matching lower bound where possible, or surface a new regime (decoupled costs, an irreducible error floor). Boundary: an elegant lens that never appears in the proof, a stated rate with an error, or a bound that secretly hinges on an unbounded or unsettable constant collapses credibility instantly.
5. Anchor the theory to the exact deployment it claims: validate empirically in the same system setting asserted (decentralized if the claim is decentralized), and confront the practical regime the pivot lives or dies in (signal-to-noise, parameter-free operation, real heterogeneity). Boundary: theory-only contributions in crowded subareas, or a practice-claim validated only in a mismatched or simplified setting, fail to clear the bar even when the math is sound.

### Selection Basis · When to pick this route

Pick this instantiation when your gap lives inside a multi-node optimization protocol (federated, decentralized, or multi-agent) and the load-bearing assumption is about the protocol's system structure — where a mechanism resides, whether local work is harm or resource, whether two events must be coupled — rather than a property of a single estimator, a single-machine operator, or a privacy-accounting ledger.

### Differentiation vs. sibling routes

Cluster 19 also pivots a hard operator into a smooth one (truncation → dampening), but it does so for a single estimator on one machine and re-derives a distribution-free generalization bound that then becomes the end-to-end training objective; this cluster keeps the same kind of operator swap (and several other pivot forms) inside a multi-node protocol and re-derives convergence or sample–communication bounds whose operative variables are nodes, synchronization rounds, participation, and inter-agent heterogeneity rather than a single estimator's variance. It further differs from cluster 29, whose pivot establishes a new property of the projection operator within single-agent constrained optimization, and from cluster 11, which pivots accounting/composition bounds for repeated privacy-sensitive trials over a shared pool; here the assumption under audit is the architecture of distributed iterative updates — who computes, who corrects, and when they synchronize — not a constraint-set geometry or a privacy ledger.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions perform three observable moves that rejected ones skip. First, after naming the assumption they verify the pivoted condition concretely — measuring that the weaker condition holds in real or natural data, or that the violated property is reachable by a bounded adversary — whereas rejected papers relax an assumption and immediately substitute an equally strong or unverifiable one (a linear-Gaussian form, an abstract regularity condition with no exhibited satisfying function class). Second, accepted relaxations ship a tightness certificate — a matching lower bound, an exact algebraic equivalence, or an impossibility result — while rejected ones offer only a one-directional upper bound or a bare empirical demonstration, leaving open whether the pivot was the real barrier or just loose analysis. Third, accepted papers establish that prior methods fail precisely because of the audited assumption via an explicit counterexample or failure-case characterization, and for exploits they trace success to a structural pipeline mechanism that becomes a reusable template; rejected papers instead present the work as a generalization or an isolated trick, bundle off-the-shelf components without isolating the load-bearing pivot, or never exercise the theoretical tool they claim as their contribution.

### Top-Tier vs. High-Cited Substrate Gap

With a moderate HC sample (~10 papers, several of them attacks, benchmarks, or scaling studies), the pattern is that HC papers pivot on an assumption and characterize the consequence at scale or package it as urgently needed reusable infrastructure — a power-law fit for an attack, a measured safety/helpfulness trade-off, a large boundary-targeting benchmark, a broadly transferable defense — but typically stop at empirical characterization or a single bound. Oral papers add a tightness certificate on top of the same pivot: a matching lower bound, an exact equivalence, an identifiability proof, or an impossibility/optimality result that converts 'this works and here is how well' into 'this is provably the right lever and here is the exact boundary.' Oral papers also more often formalize the failure modes of prior approaches before presenting the positive result, so the pivot reads as a principled diagnosis rather than a strong empirical finding. Given the sample size this is a tendency rather than a strict law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · If your headline reframing never does work in the proof — and the subarea is already well-studied — reviewers see decoration rather than contribution, and any rate error finishes the job. Pivot the assumption with a single sharp reframing: relabel the 'harm' as a resource, relocate the mechanism to a different node, decouple two coupled operations, or replace a hard operator with a smooth or structural surrogate. Compress the move to one sentence ('local steps reduce variance rather than amplify drift'). Boundary: if the move merely unions two known primitives without a stated mechanism for their synergy, it will read as amalgamation, not a pivot. 
- **Microsoft card synthesis** · A result that drops out of standard analysis once you sanitize the hard regime away (no adversarial majority, quadratic-only, bounded magnitudes) is discounted as expected and easy, even by sympathetic readers. Re-derive the convergence or complexity guarantee under BOTH the pivoted assumption and the realistic system conditions the field actually deploys — heterogeneity, partial/asynchronous participation, compression, privacy. Boundary: re-deriving only inside a sanitized regime (quadratic loss, no round-majority adversary, bounded magnitudes) assumes the hard case away and yields a result reviewers dismiss as expected and easy. 
- **Microsoft card synthesis** · Combining several known primitives without demonstrating that the combination yields more than the sum of its parts collapses to 'amalgamation, modest novelty.' Make the reframing demonstrably load-bearing — verify the new guarantee is produced BY the pivot, not merely decorated with it. Tie a tight upper bound to a matching lower bound where possible, or surface a new regime (decoupled costs, an irreducible error floor). Boundary: an elegant lens that never appears in the proof, a stated rate with an error, or a bound that secretly hinges on an unbounded or unsettable constant collapses credibility instantly. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - Relabeling a per-node sub-objective as a reshapeable control variable, rather than a fixed and inherently misaligned target, can dissolve the very drift it was assumed to cause — and make running local work to convergence safe instead of harmful. - Pooled local update signals can carry enough information to drive a mechanism the field assumed had to live at the worker; relocating that mechanism to the coordinator removes per-worker state and communication cost without losing adaptivity.

Reject/Incomplete · - If your headline reframing never does work in the proof — and the subarea is already well-studied — reviewers see decoration rather than contribution, and any rate error finishes the job. - A result that drops out of standard analysis once you sanitize the hard regime away (no adversarial majority, quadratic-only, bounded magnitudes) is discounted as expected and easy, even by sympathetic readers.

## CMP-C29 · Assumption Audit And Pivot · C29

### Tactical pattern

The shared move is to take an existing convergence or regret guarantee for an iterative first-order/adaptive update procedure (gradient descent, per-coordinate adaptive methods, Polyak/clipped/shuffling variants, interacting-particle or policy-gradient updates) and pivot the single regularity-or-target assumption the proof silently rests on. Concretely, authors either swap a global Lipschitz-smoothness assumption for a position- or trajectory-local one (an (L0,L1)-type or local rate-of-change bound), or replace the convergence primitive itself — exact-optimum target → a characterized neighborhood, squared-distance-to-solution measure → a direct objective-gap, metric approximation error → ordinal rank-preservation, boundedness of raw update signals → boundedness of signal residuals, mean-field limit → joint N-particle divergence. They then re-prove the rate by isolating one load-bearing object (a per-iteration progress bound, a fixed-point-preserving identity, or a cumulative-deficit decomposition) that all corollaries instantiate. The payoff is a sharper rate, a provable separation between method classes, or coverage of a nonsmooth/constrained/heavy-tailed/finite-particle regime the original assumption excluded.

### Corpus provenance

Parent assumption_audit_and_pivot. Papers 21, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Pin down the single regularity or target-criterion assumption the existing convergence proof for the procedure relies on, and argue it is not a neutral simplification but the exact thing foreclosing the result you want — a faster rate, a separation between method classes, or applicability to a harder regime. The diagnosis must attribute the persistent theory–practice gap to the assumption itself, not to insufficient proof sophistication. Importing an assumption from a neighboring literature without showing it is the load-bearing obstacle in your own setting invites the 'borrowed assumption, benefits uninvestigated' dismissal.
2. Replace that assumption with the weakest condition that still admits a clean proof: either a position/trajectory-local version of the regularity, or an entirely different convergence primitive — a neighborhood instead of the exact optimum, a direct objective-gap instead of geometric proximity, an ordinal/rank condition instead of metric error, residual-of-signal instead of raw signal, or a lifted joint object instead of a limiting approximation. The replacement must be verifiable and exhibited on concrete function or problem classes; a condition no one can check is read as reverse-engineered to make the proof close.
3. Re-derive the rate from scratch under the new condition, and isolate the one load-bearing inequality, identity, or decomposition that every corollary instantiates — a single per-iteration progress bound, a fixed-point-preserving substitution, or a split of the rate-controlling quantity into a universally-bounded part and an assumption-sensitive part. Confirm the bound stays tight and that no hidden constant in the big-O explodes at the parameter limit where you claim the result is strongest.
4. Prove the new condition strictly buys something the old one could not: a separation showing one method class converges where another provably diverges, a faster rate than the prior bound, or coverage of a nonsmooth, constrained, heavy-tailed, or finite-sample regime the original assumption silently excluded. A relaxation that yields only the baseline rate with cosmetic algorithmic changes will be read as an incremental extension over the closest existing method, however elegant the proof.
5. Anchor the abstract guarantee to the motivating practice: name at least one concrete setting where the weakened condition demonstrably holds and where the procedure's advantage is observable, rather than stopping at the theorem. A single toy instance or a narrow benchmark-only validation leaves reviewers unable to judge whether the relaxed assumption captures a real advance, and a theorem stated without formal assumptions is treated as not-yet-a-paper.

### Selection Basis · When to pick this route

Pick this instantiation when the artifact whose assumption you are auditing is a convergence or regret guarantee for an iterative update procedure, the load-bearing assumption is a regularity condition or a convergence-target/measurement criterion, and the payoff you seek is a rate, a class separation, or coverage of a harder regime — not a generalization bound or a new architectural mechanism.

### Differentiation vs. sibling routes

This cluster pivots the assumption of a *convergence/regret guarantee for an iterative optimization dynamics* and keeps the procedure essentially fixed, changing only the analytical primitive (regularity condition, convergence target, or measurement criterion) to re-prove a rate. Sibling cluster 19 also lives in the optimization/learning-theory space but its move is to *modify the operator itself* — replacing a hard truncation with a smooth dampening — and then derive a distribution-free *generalization* bound that it optimizes as the training objective; the target is statistical (generalization) and the algorithm is altered, whereas here the target is dynamics (rate/separation) and the algorithm is held constant. It is likewise distinct from sibling cluster 28, whose move is architectural decoupling of distributed optimization into a local update and an aggregation-side optimizer rather than auditing a load-bearing assumption of an existing proof.

### Top-Tier vs. Deficient/Reject Gap

Accepted executions perform three observable moves that rejected ones skip. First, after naming the assumption they verify the pivoted condition concretely — measuring that the weaker condition holds in real or natural data, or that the violated property is reachable by a bounded adversary — whereas rejected papers relax an assumption and immediately substitute an equally strong or unverifiable one (a linear-Gaussian form, an abstract regularity condition with no exhibited satisfying function class). Second, accepted relaxations ship a tightness certificate — a matching lower bound, an exact algebraic equivalence, or an impossibility result — while rejected ones offer only a one-directional upper bound or a bare empirical demonstration, leaving open whether the pivot was the real barrier or just loose analysis. Third, accepted papers establish that prior methods fail precisely because of the audited assumption via an explicit counterexample or failure-case characterization, and for exploits they trace success to a structural pipeline mechanism that becomes a reusable template; rejected papers instead present the work as a generalization or an isolated trick, bundle off-the-shelf components without isolating the load-bearing pivot, or never exercise the theoretical tool they claim as their contribution.

### Top-Tier vs. High-Cited Substrate Gap

With a moderate HC sample (~10 papers, several of them attacks, benchmarks, or scaling studies), the pattern is that HC papers pivot on an assumption and characterize the consequence at scale or package it as urgently needed reusable infrastructure — a power-law fit for an attack, a measured safety/helpfulness trade-off, a large boundary-targeting benchmark, a broadly transferable defense — but typically stop at empirical characterization or a single bound. Oral papers add a tightness certificate on top of the same pivot: a matching lower bound, an exact equivalence, an identifiability proof, or an impossibility/optimality result that converts 'this works and here is how well' into 'this is provably the right lever and here is the exact boundary.' Oral papers also more often formalize the failure modes of prior approaches before presenting the positive result, so the pivot reads as a principled diagnosis rather than a strong empirical finding. Given the sample size this is a tendency rather than a strict law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · A weakened assumption that no known function class is shown to satisfy reads as engineered to close the proof, not as a genuine generalization — characterize when it holds or it sinks the paper. Replace that assumption with the weakest condition that still admits a clean proof: either a position/trajectory-local version of the regularity, or an entirely different convergence primitive — a neighborhood instead of the exact optimum, a direct objective-gap instead of geometric proximity, an ordinal/rank condition instead of metric error, residual-of-signal instead of raw signal, or a lifted joint object instead of a limiting approximation. The replacement must be verifiable and exhibited on concrete function or problem classes; a condition no one can check is read as reverse-engineered to make the proof close. 
- **Microsoft card synthesis** · Borrowing a relaxed condition from a neighboring literature without demonstrating its concrete benefit in your own setting leaves reviewers asking what the assumption actually buys. Re-derive the rate from scratch under the new condition, and isolate the one load-bearing inequality, identity, or decomposition that every corollary instantiates — a single per-iteration progress bound, a fixed-point-preserving substitution, or a split of the rate-controlling quantity into a universally-bounded part and an assumption-sensitive part. Confirm the bound stays tight and that no hidden constant in the big-O explodes at the parameter limit where you claim the result is strongest. 
- **Microsoft card synthesis** · Re-deriving a rate that merely matches the baseline with near-identical algorithmic changes is read as an incremental extension, however clean the analysis. Prove the new condition strictly buys something the old one could not: a separation showing one method class converges where another provably diverges, a faster rate than the prior bound, or coverage of a nonsmooth, constrained, heavy-tailed, or finite-sample regime the original assumption silently excluded. A relaxation that yields only the baseline rate with cosmetic algorithmic changes will be read as an incremental extension over the closest existing method, however elegant the proof. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - The highest-value assumption to attack is not the one that simplifies the proof but the one that silently erases the exact regime where your method's advantage would appear — relax that and a separation between method classes falls out. - Switching the convergence target from the exact optimum to a neighborhood whose radius you explicitly characterize can unlock a strictly faster rate while staying compatible with mechanisms that exact convergence forbids.

Reject/Incomplete · - A weakened assumption that no known function class is shown to satisfy reads as engineered to close the proof, not as a genuine generalization — characterize when it holds or it sinks the paper. - Borrowing a relaxed condition from a neighboring literature without demonstrating its concrete benefit in your own setting leaves reviewers asking what the assumption actually buys.

## CMP-C30 · Architectural Operator Substitution · C30

### Tactical pattern

This cluster treats the second-order/curvature object of the *training dynamics* — the Hessian, Gauss-Newton matrix, limiting NTK/linearized kernel, Fisher/natural-gradient metric, or gradient-flow vector field — as the operator to substitute or reshape, then discharges a spectral proof obligation. Two concrete instantiations recur. (a) Replace exact curvature with a structurally cheaper surrogate that provably retains the load-bearing spectral content: a Kronecker-factored/block-diagonal approximation, a low-rank truncation, a fixed curvature proxy folded into a first-order step, or an exact equivalence that reframes a second-order ranking criterion as a first-order gradient-outlier statistic. (b) Reparameterize or lift the variable — degree-lifting, product-form factorization, value-preserving symmetry teleportation, early-detected low-dimensional update subspace — so the landscape's curvature spectrum is reshaped: spurious minima acquire negative curvature, or the limiting kernel stays strictly positive definite at a smaller rank. The load-bearing artifact is always a spectral guarantee — positive-definiteness of the composite/limiting curvature matrix, a saddle-escape or eigenvalue-threshold result, a conditioning-decoupled convergence rate, or a completeness theorem for conserved quantities.

### Corpus provenance

Parent architectural_operator_substitution. Papers 20, positive None, deficient None, p_pos unreported. Venues: Microsoft ResearchStudio-Idea conference corpus. Upstream publishes cluster size without per-cluster outcome counts.

### Step-by-Step Writing & Evidence Route

1. Name the exact second-order quantity that governs the outcome you care about — not 'curvature is expensive' but the specific spectral object: the smallest eigenvalue that throttles the step size, the outlier eigenvalues that create spurious minima, the limiting kernel's positive-definiteness, or the dimension of the conserved-quantity space. Tie the bottleneck (slow convergence, trapped optimization, infeasible attribution) to this one quantity. Attempts that merely observe 'second-order methods are costly' and reach for a generic proxy without isolating which spectral quantity is load-bearing will read as incremental.
2. Pick the substitution direction. Either (a) replace the object with a structurally cheaper surrogate that keeps the load-bearing spectral content, or (b) reparameterize/lift the variable so the spectrum itself is reshaped in your favor. The surrogate or reparameterization must exploit a structural property latent in *this* problem — low-rank update increments, a factorized parameterization, composability across operator types, an invariant subspace — rather than importing an off-the-shelf approximation that happens to be cheap.
3. Prove that the substitute preserves the essential spectral property for your actual structure. Establish positive-definiteness of the *composite* matrix (e.g. when operator-constrained terms mix direct and transformed evaluations), derive the saddle-escape or rank-threshold result, or show the cheap and expensive criteria are *exactly* equivalent. Do not assume a positive-definiteness or no-spurious-minima result from a prior, simpler setting carries over by analogy — the composite/operator-mixed object usually breaks the inherited proof and the gap must be closed independently.
4. Convert the spectral guarantee into the end-quantity the field rewards: a finite, computable threshold (lifting degree, factorization rank), a convergence rate decoupled from the condition number, a generalization or attribution bound, or a completeness claim that no further invariants exist. The condition under which the guarantee binds must be verifiable and non-vacuous; a bound resting on an unproven ansatz, or one that degrades under the curse of dimensionality or unestimable distributional structure, undermines the whole chain.
5. Validate that the substitution moves the needle against the strongest available baseline — the cheap surrogate matches the exact second-order method's quality, or the reshaped landscape delivers the claimed escape/convergence empirically. A correct theorem proven only in a contrived regime (width-1 layers, a single response-function form, infinite width with no finite-width discussion) or shipped without strong baselines reads as an artifact of the assumptions rather than a general advance.

### Selection Basis · When to pick this route

Choose this instantiation when your bottleneck lives in the second-order structure of the training dynamics — the Hessian/NTK/Fisher spectrum, ill-conditioning, spurious-minima or saddle geometry, or curvature-based scoring — rather than in a forward-pass operator's runtime or a representation's expressive capacity. The tell is that the quantity you need to control is a spectral property of how learning proceeds, not of what the network computes on a single input.

### Differentiation vs. sibling routes

Sibling cluster 12 also wields Hessian eigenvalue spectra, but it keeps an existing forward-pass module intact and uses curvature as a *diagnostic lens* to re-attribute that module's generalization to landscape flattening — curvature is the explanatory instrument, the module is unchanged. Cluster 30 instead makes the curvature/second-order object of the *optimization dynamics itself* the thing it substitutes, approximates, or reshapes, and its deliverable is an operational guarantee (saddle escape, conditioning-decoupled convergence, scalable attribution, conserved-quantity completeness) rather than a mechanistic re-attribution. It is likewise distinct from cluster 14, whose substituted object is a forward-pass representation (dual content/position vectors with disentangled interaction terms) in service of expressivity, not a second-order object in service of training-dynamics behavior. In short: 12 reads curvature to reinterpret a layer, 14 swaps the representation inside the forward map, and 30 substitutes or re-conditions the curvature operator that drives learning.

### Top-Tier vs. Deficient/Reject Gap

The sharpest observable split is proof versus assertion of preservation: accepted work names a specific, previously-unrecognized structural invariant (a positivity constraint, a low-rank-plus-well-conditioned decomposition, a bounded-sparsity property, a bijective dual) and proves the cheaper surrogate retains the essential quantity, whereas rejected work substitutes an already-known cheaper form and supports equivalence empirically or only on a contrived regime (single experiment, degenerate width, unproven ansatz). Accepted papers go further and pin down necessity — matching lower bounds, proofs that each ingredient alone is insufficient, or a demonstration that training independently recovers the constructed configuration — while rejected papers present one feasible cheaper form without arguing why it is the right one or why the discarded structure was redundant. Accepted work also isolates the substitution's effect with ablations and reports a concrete complexity collapse against the strongest efficient alternatives; rejected work confounds the gain with co-introduced components or compares only to the original expensive baseline. Finally, rejected substitutions frequently leave the true bottleneck untouched (the surrounding modules or the training signal), producing unexplained or saturated gains, whereas accepted ones diagnose the binding constraint correctly before swapping it.

### Top-Tier vs. High-Cited Substrate Gap

The high-cited-but-non-Oral sample here (roughly ten papers) is dominated by strong, immediately adoptable substitutions — disentangled or convolution-generated positional encodings, large-kernel convolutions replacing attention, residual-MLP backbones, anchor-box queries, gather-and-distribute fusion — that win decisively on empirical effectiveness, simplicity, and drop-in usability, and several were explicitly tagged by reviewers as 'incremental' in novelty (the core mechanism recombined from prior art). What lets a substitution graduate to Oral is the addition of a closed formal result that grounds the swap: a provable preservation guarantee (unbiased estimation, numerical stability, simultaneous path-length-and-complexity bounds, a spurious-minima-free landscape theorem), a matching lower bound establishing optimality, or a constructive equivalence that training is then shown to recover — rather than a mechanism whose justification remains empirical. Put concretely, HC papers establish that the cheaper operator works and is widely usable, often releasing code that drives adoption; Oral papers additionally close a theoretical gap or resolve/unify an open question, so the substitution carries both the engineering payoff and a proof of why it must work. The HC sample is small, so this should be read as a directional pattern rather than a hard law.

### Referee Risk Matrix & Tactical Failure Modes

- **Microsoft card synthesis** · Restructuring a known cheap curvature proxy into a drop-in first-order update reads as incremental unless you isolate and prove the specific spectral quantity it uniquely preserves. Pick the substitution direction. Either (a) replace the object with a structurally cheaper surrogate that keeps the load-bearing spectral content, or (b) reparameterize/lift the variable so the spectrum itself is reshaped in your favor. The surrogate or reparameterization must exploit a structural property latent in *this* problem — low-rank update increments, a factorized parameterization, composability across operator types, an invariant subspace — rather than importing an off-the-shelf approximation that happens to be cheap. 
- **Microsoft card synthesis** · A spectral-equivalence ansatz that is empirically suggestive but formally unproven becomes a single point of failure that collapses every theorem built on top of it. Prove that the substitute preserves the essential spectral property for your actual structure. Establish positive-definiteness of the *composite* matrix (e.g. when operator-constrained terms mix direct and transformed evaluations), derive the saddle-escape or rank-threshold result, or show the cheap and expensive criteria are *exactly* equivalent. Do not assume a positive-definiteness or no-spurious-minima result from a prior, simpler setting carries over by analogy — the composite/operator-mixed object usually breaks the inherited proof and the gap must be closed independently. 
- **Microsoft card synthesis** · Maintaining a curvature surrogate by incremental low-rank updates is not novel on its own, and a regret/convergence analysis that ignores the drift between the surrogate and the true low-rank object yields an unsound guarantee. Convert the spectral guarantee into the end-quantity the field rewards: a finite, computable threshold (lifting degree, factorization rank), a convergence rate decoupled from the condition number, a generalization or attribution bound, or a completeness claim that no further invariants exist. The condition under which the guarantee binds must be verifiable and non-vacuous; a bound resting on an unproven ansatz, or one that degrades under the curse of dimensionality or unestimable distributional structure, undermines the whole chain. 

### Paper-Agnostic Empirical Lessons

Top/Accept · - A relaxation device used elsewhere only to build convex surrogates can be transplanted into a non-convex landscape to inject negative curvature at spurious stationary points, converting trapped minima into escapable strict saddles. - Reducing an infinite-dimensional question — what is preserved across all descent trajectories? — to a finite Lie-algebraic computation lets you both enumerate the conserved quantities and certify that the list is complete.

Reject/Incomplete · - Restructuring a known cheap curvature proxy into a drop-in first-order update reads as incremental unless you isolate and prove the specific spectral quantity it uniquely preserves. - A spectral-equivalence ansatz that is empirically suggestive but formally unproven becomes a single point of failure that collapses every theorem built on top of it.
