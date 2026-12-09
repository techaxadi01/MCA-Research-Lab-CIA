# End-Trimester Presentation Blueprint & Speaker Notes (`ppt_blueprint.md`)

## Presentation Constraints & Guidelines
- **Template:** Official CHRIST (Deemed to be University) PowerPoint Template.
- **Slide Count:** 10 core content slides (Slides 1–10), excluding Slide 0 (Title Slide) and Slide 11 (Thank You / Q&A Slide).
- **Duration:** 10 minutes total (~45–55 seconds per content slide).
- **Visual Placement:**
  - Slide 6: Pipeline Architecture Diagram (`Fig. 1` from paper)
  - Slide 7: Cleaning Audit Histograms (`Fig. 2`) + Spectral Dispersion Boxplot (`Fig. 3`)
  - Slide 8: Correlation Matrix Heatmap (`Fig. 4`) + Diagnostic Separability Scatterplot (`Fig. 5`)

---

## Slide 0: Title Slide (Excluded from 5–10 count)

### Slide Content
- **Title:** Integrating Multispectral Satellite Imagery and Oceanographic Reanalysis for Spatio-Temporal Detection and Bio-Optical Profiling of *Noctiluca scintillans* Blooms in the Northern Arabian Sea
- **Student:** Aditya Kumar (Register No: 2647203)
- **Guide:** Dr. Chandra J
- **Department:** Department of Computer Science and Data Science
- **Institution:** School of Sciences, CHRIST (Deemed to be University), Bengaluru

### Speaker Notes
Good morning to the respected panel and my guide, Dr. Chandra J. I am Aditya Kumar, Register Number 2647203, from the Department of Computer Science and Data Science. Today, I am presenting my research paper titled *Integrating Multispectral Satellite Imagery and Oceanographic Reanalysis for Spatio-Temporal Detection and Bio-Optical Profiling of Noctiluca scintillans Blooms in the Northern Arabian Sea*.

---

## Slide 1: Introduction & Domain Context

### Slide Content
- **Winter Ecosystem Shift:** Recurring winter northeast monsoon blooms (Dec–Mar) in the Northern Arabian Sea ($10^\circ\text{N}\text{--}25^\circ\text{N}, 50^\circ\text{E}\text{--}75^\circ\text{E}$) have shifted from diatoms to green *Noctiluca scintillans*.
- **Mixotrophic Advantage:** Hosts green prasinophyte endosymbionts (*Pedinomonas noctilucae*), thriving via photosynthesis and grazing under silicate limitation [1].
- **Trophic & Hypoxia Impact:** Unpalatable to copepods; bypasses pelagic fisheries [2] and triggers severe coastal hypoxia and coral damage upon decay (UN SDG 14) [3].
- **Marine Informatics Approach:** Pairs satellite ocean color imagery (MODIS-Aqua, VIIRS, OLCI) with CMEMS ocean and ERA5 weather reanalyses [4].

### Speaker Notes
Over the past two decades, the winter northeast monsoon ecosystem in the Northern Arabian Sea has undergone a major shift. Historically, cold monsoon winds cooled the surface and brought up nitrate and silicate that fueled diatom blooms and supported commercial fisheries. Recently, stronger stratification and low silicate have allowed the green dinoflagellate *Noctiluca scintillans* to dominate. Because it carries photosynthetic green endosymbionts, it grows through both sunlight and grazing. However, fish-supporting copepods avoid eating it, and when these massive blooms die and sink, bacterial decay strips dissolved oxygen from coastal waters, threatening marine life and UN SDG 14. To track this across vast ocean basins, we combine satellite ocean color imagery with physical ocean-atmosphere reanalyses.

---

## Slide 2: Problem Statement

### Slide Content
- **Spectral Misclassification:** Standard blue-green Chlorophyll-$a$ ratios ($R_{rs}(443)/R_{rs}(555)$) confuse *Noctiluca* endosymbionts with diatoms and coastal sediments.
- **Severe Winter Data Loss:** Episodic cloud cover (MCAR) and steep winter solar zenith angles ($SZA > 70^\circ$, MNAR) cause near-infrared atmospheric correction failures (`ATMFAIL`).
- **Surface–Subsurface Decoupling:** 2D satellite reflectance maps cannot observe vertical convective mixing or mixed-layer deepening driving bloom onset.
- **Univariate Noise:** Scalar chlorophyll time series contain strong interannual autocorrelation (red noise) that hides genuine trends [5].

### Speaker Notes
Monitoring green *Noctiluca* from space faces four core operational problems. First, standard blue-green chlorophyll algorithms fail to separate *Noctiluca* from regular diatoms because green endosymbionts depress blue reflectance and peak in the green spectrum. Second, winter satellite passes suffer from heavy pixel loss—clouds drop green-band pixels, while low winter sun angles above 70 degrees break standard atmospheric correction in blue bands. Third, optical satellites only see the top surface layer, leaving bloom detections disconnected from the subsurface mixing that triggers them. Finally, single-variable chlorophyll records contain heavy year-to-year red noise.

---

## Slide 3: Research Objectives

### Slide Content
- **Objective 1 — Regime-Conditioned Radiometric Reconstruction:**
  - Screen out unphysical glint and negative radiance outliers ($0 < R_{rs} \le 0.025\text{ sr}^{-1}$) and impute cloud and high-zenith ($SZA > 72^\circ$) gaps within local SST and MLD quartiles.
- **Objective 2 — Narrow-Band Bio-Optical Profiling:**
  - Isolate green *Noctiluca* blooms from diatom waters using the Noctiluca Reflectance Ratio ($NRR = R_{rs}(531)/R_{rs}(510)$) and invert surface cell counts ($N_{\text{cells}}$).
- **Objective 3 — Hydrodynamic & Atmospheric Coupling:**
  - Evaluate statistical covariances between inverted bloom intensity and physical drivers (SST, MLD, $10\text{ m}$ wind speed, and downward solar radiation).

### Speaker Notes
To address these problems, our study focuses on three clear objectives. First, to build a regime-conditioned preprocessing routine that screens out unphysical glint outliers and fills cloud and high-solar-zenith gaps using local oceanographic quartiles. Second, to separate *Noctiluca* from background diatoms using the narrow-band green ratio at 531 and 510 nanometers and invert surface cell densities. Third, to link those bloom estimates with CMEMS ocean physics and ERA5 weather variables to verify what triggers winter outbreaks.

---

## Slide 4: Summary & Findings from Literature

### Slide Content
- **Two-Stage Convective Bloom Trigger:** Cold northeast monsoon winds cool the surface and deepen the mixed layer ($70\text{–}80\text{ m}$) to entrain nitrate, followed by daytime solar shoaling above Sverdrup's critical depth (*Shi & Wang [8]; Sarma et al. [7]; Lakshmi et al. [11]*).
- **Silicate Limitation & Mixotrophy:** Silicate depletion halts diatom growth while mixotrophic *Noctiluca* proliferates (*Xiang et al. [6]; Kuttippurath et al. [10]*).
- **Narrow-Band Green Bio-Optics:** $R_{rs}(531)/R_{rs}(510)$ tracks *Noctiluca* density ($R^2_{\text{adj}} = 0.99$) via endosymbiont backscattering at $531\text{ nm}$ and carotenoid absorption at $510\text{ nm}$ (*Pandi et al. [15]; Baliarsingh et al. [14]*).
- **High-SZA Bias & Gap Reconstruction:** Steep zenith angles ($> 70^\circ$) induce $-38.59\%$ bias; conditioning imputation on physical variables preserves local gradients (*Li et al. [12]; Castant et al. [13]*).

### Speaker Notes
From reviewing twenty foundational papers across marine optics, ocean physics, and satellite radiometry, four key findings guide our work. First, winter blooms follow a two-step physical trigger: northeast monsoon winds cool the surface and deepen the mixed layer to bring up nitrate, and daytime sunlight then stabilizes the upper layer above the critical depth. Second, once silicate runs out, diatoms stop growing while mixotrophic *Noctiluca* takes over. Third, field cruises aboard Sagar Sampada proved that the 531-to-510 nanometer band ratio tracks cell counts with an adjusted R-squared of 0.99. Fourth, high solar zenith angles cause severe blue-band data loss, which is best repaired by conditioning imputation on co-located physical ocean states.

---

## Slide 5: Research Gap

### Slide Content
- **Disconnected Analytical Tasks:** Prior studies treat winter radiometric gap filling, narrow-band green cell estimation, and ocean-atmosphere reanalysis coupling as separate workflows.
- **Unrepaired Winter Spatial Voids:** Operational Level-3 satellite composites discard cloud-masked and steep-zenith pixels without regime-aware reconstruction.
- **Need for Unified Validation:** Lack of a single reproducible workflow that repairs missing winter pixels within local SST/MLD regimes before validating narrow-band bloom thresholds against physical drivers.

### Speaker Notes
Synthesizing the literature reveals a clear research gap. Existing studies have largely addressed winter atmospheric data loss, narrow-band *Noctiluca* detection, and ocean-atmosphere reanalysis coupling as separate tasks. Standard satellite composites simply leave large blank voids during cloudy or low-sun winter passes. There is a need for an integrated, reproducible pipeline that first reconstructs missing winter pixels within local temperature and mixed-layer regimes, and then directly validates narrow-band bloom thresholds against physical ocean and weather drivers.

---

## Slide 6: Methodology — Existing vs. Proposed Framework

### Slide Content (Left Column)
- **Existing Methodologies:**
  - NASA `OCx` ($443/555\text{ nm}$) suffers spectral confusion from CDOM and endosymbiont pigments [14], [16]; fixed-slope GSM models overestimate backscattering by up to $50\%$ [17].
  - Standard L3 composites drop cloudy and high-SZA pixels without filling gaps [12].
- **Proposed 3-Stage Integrated Workflow:**
  - **Inputs:** MODIS-Aqua L3 Chl-$a$ ($4\text{ km}$), PANGAEA archives ($68,641$ $R_{rs}$ profiles) [19], CMEMS (`thetao`, `mlotst`) [8], and ERA5 ($10\text{ m}$ wind, `ssrd`) [13] across $1,200$ profiles ($10^\circ\text{N}\text{--}25^\circ\text{N}, 50^\circ\text{E}\text{--}75^\circ\text{E}$).
  - **Stage 1 (QC & Imputation):** Domain filter ($0 < R_{rs} \le 0.025\text{ sr}^{-1}$) + SST-quartile ($443\text{ nm}$) and MLD-quartile ($510\text{–}555\text{ nm}$) median fill.
  - **Stage 2 (Bio-Optical Inversion):** $NRR = R_{rs}(531)/R_{rs}(510)$ (bloom flag $NRR \ge 1.25$) and $N_{\text{cells}} = \max(0, 89360 - 72133[R_{rs}(510)/R_{rs}(531)])$ [15].
  - **Stage 3 (Driver Coupling):** Pearson correlation audit with SST, MLD, Wind Speed, and SSRD.

### Visual (Right Column)
- Insert **Fig. 1** (`fig1_architecture.png` — Integrated 3-Stage Workflow Diagram)

### Speaker Notes
Unlike existing methods that rely on blue-green ratios and discard cloudy or high-zenith pixels, our proposed three-stage workflow integrates multi-source observations into one pipeline. We combine February 2021 MODIS-Aqua Level-3 grids, PANGAEA in situ spectral records, CMEMS sea surface temperature and mixed-layer depth, and ERA5 wind and solar radiation across 1,200 spatial profiles. In Stage 1, we remove glint and negative radiance outliers outside 0.025 inverse steradians, and fill cloud and high-zenith gaps using median values grouped by local SST and MLD quartiles. In Stage 2, we compute the Noctiluca Reflectance Ratio at 531 over 510 nanometers and invert cell density using Pandi's empirical formula. In Stage 3, we evaluate covariances against physical drivers.

---

## Slide 7: Result Analysis — Preprocessing & Dispersion Audit

### Slide Content (Top / Left)
- **February 2021 Regional Baseline:** $56,706$ valid MODIS Chl-$a$ pixels ($\text{mean} = 1.62\text{ mg m}^{-3}$); $\text{SST} = 25.86 \pm 1.62^\circ\text{C}$; $\text{MLD} = 22.61 \pm 6.65\text{ m}$; $\text{Wind} = 2.97 \pm 1.54\text{ m s}^{-1}$; $\text{SSRD} = 246.31 \pm 9.37\text{ W m}^{-2}$.
- **Missingness & Outlier Recovery:**
  - Raw missingness: **$21.3\%$** at $443\text{ nm}$, **$31.2\%$** at $510\text{ nm}$ (high SZA), and **$12.7\%$** at $531/555\text{ nm}$ (clouds).
  - Post-imputation: **$0.0\%$ missingness**; $R_{rs}(531)$ dispersion tightened from $0.0060 \pm 0.0057$ to $0.0053 \pm 0.0014\text{ sr}^{-1}$.
- **Spectral Dispersion:** $R_{rs}(531)$ shows higher upward spread from green endosymbiont scattering, while $R_{rs}(510)$ clusters tightly around pigment absorption.

### Visuals (Bottom / Right — Side by Side)
- Insert **Fig. 2** (`fig2_cleaning_audit.png` — Pre- and post-imputation $R_{rs}(531)$ distributions)
- Insert **Fig. 3** (`fig3_dispersion_boxplot.png` — Visible reflectance channel dispersion boxplot)

### Speaker Notes
Turning to our results, the initial radiometric audit showed substantial winter data degradation: clouds removed 12.7% of green pixels, while steep solar zenith angles above 72 degrees knocked out 21.3% of pixels at 443 nanometers and 31.2% at 510 nanometers, alongside extreme glint spikes at 531 nanometers. As shown in the left plot, filtering outliers and applying SST- and MLD-quartile median imputation reduced missingness to zero percent and restored a clean distribution, tightening the 531 nanometer standard deviation from 0.0057 down to 0.0014. On the right, the boxplot confirms the expected optical signature: high upward spread at 531 nanometers from green endosymbiont backscattering, contrasted with tight clustering at 510 nanometers due to carotenoid absorption.

---

## Slide 8: Result Analysis — Diagnostic Separability & Physical Drivers

### Slide Content (Top / Left)
- **Diagnostic Separability:**
  - Conventional `OCx` ($443/555\text{ nm}$) correlates negatively with $N_{\text{cells}}$ (**$r = -0.71, p < 0.001$**), misclassifying high-biomass blooms.
  - Narrow-band **$NRR$ ($531/510\text{ nm}$)** tracks $N_{\text{cells}}$ at **$r = 0.96$ ($p < 0.001$)**; cutoff **$NRR \ge 1.25$** isolates $373$ bloom cases across $435$ active profiles.
- **Physical & Atmospheric Triggers:**
  - Positive covariance with **MLD ($r = 0.33$)** and **$10\text{ m}$ Wind Speed ($r = 0.31$)**; inverse covariance with **SST ($r = -0.22$)**.
  - Confirms cold monsoon winds deepen the mixed layer to entrain nutrients, while solar radiation ($\text{SSRD} = 246.31\text{ W m}^{-2}$) stabilizes the surface layer above the critical depth.

### Visuals (Bottom / Right — Side by Side)
- Insert **Fig. 4** (`fig4_correlation_heatmap.png` — Physical forcing and bloom index correlations)
- Insert **Fig. 5** (`fig5_diagnostic_separability.png` — Separability of NRR versus OCx ratios)

### Speaker Notes
When we compare diagnostic performance, the weakness of conventional chlorophyll ratios becomes clear: the standard 443-to-555 nanometer ratio correlates negatively with *Noctiluca* cell counts at r equals minus 0.71 because depressed blue reflectance makes dense blooms look weak. In contrast, our narrow-band NRR index tracks inverted cell density at r equals 0.96, and the scatterplot on the right shows how the cutoff of NRR greater than or equal to 1.25 cleanly separates 373 bloom events from background diatom waters. In the correlation heatmap on the left, *Noctiluca* abundance correlates positively with mixed-layer depth and wind speed, and negatively with sea surface temperature, confirming that cold monsoon winds deepen the mixed layer to bring nutrients up before solar radiation stabilizes the surface for rapid bloom growth.

---

## Slide 9: Conclusion

### Slide Content
- **Integrated Workflow:** Pairing oceanographic regime-conditioned median imputation with the narrow-band green $NRR$ index ($R_{rs}(531)/R_{rs}(510)$) resolves winter cloud/low-sun data voids and species confusion over the Northern Arabian Sea.
- **Validated Performance:** Achieved strong agreement with inverted *Noctiluca* cell abundance ($r = 0.96$) and confirmed wind-driven mixed-layer deepening, cooler SST, and solar stabilization as primary bloom triggers.
- **Future Enhancement:** Extend the pipeline with hyperspectral NASA PACE imagery and spatiotemporal deep learning models to forecast coastal hypoxia zones before large blooms decay.

### Speaker Notes
In summary, pairing oceanographic regime-conditioned median imputation with the narrow-band green NRR index effectively overcomes winter cloud and low-sun data losses while separating green *Noctiluca scintillans* from diatoms. Our evaluation confirms a strong correlation of 0.96 with cell abundance and validates convective cooling, mixed-layer deepening, and solar stabilization as key physical triggers. Moving forward, this workflow can be enhanced for coastal early-warning systems by integrating hyperspectral data from NASA's PACE mission with spatiotemporal deep learning models to forecast low-oxygen coastal zones before large blooms collapse.

---

## Slide 10: Key References (IEEE Format)

### Slide Content
- **[1]** J. I. Goes et al., "Ecosystem state change in the Arabian Sea fuelled by the recent loss of snow over the Himalayan-Tibetan plateau region," *Sci. Rep.*, vol. 10, no. 1, p. 7422, May 2020.
- **[6]** C. Xiang et al., "The key to dinoflagellate (*Noctiluca scintillans*) blooming and outcompeting diatoms in winter off Pakistan, northern Arabian Sea," *Sci. Total Environ.*, vol. 694, p. 133396, Dec. 2019.
- **[7]** V. V. S. S. Sarma et al., "Shallow convective mixing promotes massive *Noctiluca scintillans* bloom in the northeastern Arabian Sea," *Mar. Pollut. Bull.*, vol. 138, pp. 428–436, Jan. 2019.
- **[8]** W. Shi and M. Wang, "Phytoplankton biomass dynamics in the Arabian Sea from VIIRS observations," *J. Mar. Syst.*, vol. 227, p. 103670, Mar. 2022.
- **[10]** J. Kuttippurath et al., "Recent changes in atmospheric input and primary productivity in the north Indian Ocean," *Heliyon*, vol. 9, no. 7, p. e17940, Jul. 2023.
- **[11]** R. S. Lakshmi et al., "Physicochemical controls on the initiation of phytoplankton bloom during the winter monsoon in the Arabian Sea," *Sci. Rep.*, vol. 11, no. 1, p. 13448, Jun. 2021.
- **[12]** H. Li et al., "Assessing and improving the accuracy of Visible Infrared Imaging Radiometer Suite ocean color products in environments with high solar zenith angles," *Remote Sens.*, vol. 16, no. 2, p. 339, Jan. 2024.
- **[13]** J. Castant et al., "Comprehensive gridded dataset of photosynthetically active radiation in the upper ocean from 1958 to 2022," *Remote Sens. Environ.*, vol. 311, p. 114305, Sep. 2024.
- **[14]** S. K. Baliarsingh et al., "An optical remote sensing approach for ecological monitoring of red and green *Noctiluca scintillans*," *Environ. Monit. Assess.*, vol. 189, no. 7, p. 330, Jul. 2017.
- **[15]** S. R. Pandi et al., "Empirical relationships for remote sensing reflectance and *Noctiluca scintillans* cell density in the northeastern Arabian Sea," *Mar. Pollut. Bull.*, vol. 161, p. 111770, Dec. 2020.

### Speaker Notes
These are the primary references supporting our bio-optical algorithms, atmospheric data recovery, and physical reanalysis framework. Thank you, and I am now open to any questions from the panel.

---

## Slide 11: Closing Slide (Excluded from 5–10 count)

### Slide Content
- **Thank You**
- **Questions & Discussion**
- Aditya Kumar (2647203) | Department of Computer Science and Data Science, CHRIST (Deemed to be University)

### Speaker Notes
Keep this slide displayed during your viva/Q&A session. If asked about dataset scope, explain that while the empirical validation used February 2021 regional grids and 1,200 co-located profiles alongside PANGAEA station records, the pipeline is directly scalable to multi-year daily orbital archives.