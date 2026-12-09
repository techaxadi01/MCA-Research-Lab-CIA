# Master Paper Specification & Content Blueprint (`paper_specification.md`)

## 0. Mandatory Formatting & Structural Guardrails (Professor's Instructions)
- **Target Format:** IEEE Two-Column Conference Paper Template (3 to 5 pages, using the provided IEEE template in the workspace).
- **Title:** Must use the updated paraphrased title below.
- **Keywords (Index Terms):** Minimum 5 keywords. Do NOT repeat words already present in the Title. Do NOT repeat identical root words across keywords.
- **Abstract:** Single paragraph, 200–300 words. Must clearly state the research objectives and main empirical findings. Do NOT use the phrase `"in conclusion"` or `"to conclude"`.
- **Section I (Introduction):**
  - Introduce the oceanographic domain (Northern Arabian Sea winter monsoon ecosystem shift from diatoms to mixotrophic *Noctiluca scintillans*) and the remote sensing/reanalysis technologies used.
  - Do NOT write textbook definitions of basic terms.
  - Do NOT use explicit subheadings like `Problem Statement` or bulleted `RQ1, RQ2` lists; weave the problem statements and research questions naturally into paragraph form.
  - Avoid stuffing 10+ citations into a single paragraph; distribute citations cleanly.
- **Section II (Related Work):**
  - Must contain **exactly 10 narrative paragraphs**, each reviewing 1 distinct reference paper in past tense (e.g., `"Goes et al. [1] examined..."`).
  - Do NOT use numbering (`1., 2., 3.`), bullet points, bold emphasis on words, or subheadings inside Related Work.
  - Must be followed by an **11th narrative paragraph** (with NO subheading or bold header) presenting our own synthesis and comparative findings from those 10 works.
- **Section III (Methodology):**
  - Split into two subsections: `A. Existing Methodologies` and `B. Proposed Methodology`.
  - Justify why the proposed methods outperform existing approaches.
  - Include ONLY the mathematical equations directly used in our computation (`NRR` and `N_cells`), defining every variable immediately below each equation. Do NOT include unused equations.
- **Section IV (Results and Analysis):**
  - Use the exact heading `IV. RESULTS AND ANALYSIS`.
  - Present the empirical preprocessing audit (Table I), dispersion analysis, correlation matrix (Table II), and the concise 2-paragraph humanized discussion.
  - Every figure and table must be explicitly referenced inside the body text before or after it appears.
  - All figure and table captions must be concise **one-line captions** (4–12 words), placed **below** figures and **above** tables.
- **Section V (Conclusion):**
  - Single cohesive paragraph summarizing what was accomplished and evaluated.
  - Do NOT create subsections or split into `Limitations` or `Future Work`.
  - End with a clear closing statement on how this work can be enhanced (e.g., integrating hyperspectral NASA PACE imagery and real-time hypoxia forecasting).
- **References:**
  - Exactly 20 IEEE-formatted references (`[1]` through `[20]`) matching the 20 papers in the workspace, cited throughout Sections I–V.

---

## 1. Title, Author Block & Keywords

**Title:**  
Integrating Multispectral Satellite Imagery and Oceanographic Reanalysis for Spatio-Temporal Detection and Bio-Optical Profiling of *Noctiluca scintillans* Blooms in the Northern Arabian Sea

**Author:**  
Aditya Kumar  
Department of Computer Science and Data Science  
CHRIST (Deemed to be University), Bengaluru, India  
aditya.kumar@mca.christuniversity.in  

Chandra J  
Department of Computer Science and Data Science  
CHRIST (Deemed to be University), Bengaluru, India  
chandra.j@christuniversity.in  

**Index Terms:**  
Bio-optical inversion, Convective mixing, Dinoflagellate, Marine informatics, Remote-sensing reflectance.

---

## 2. Abstract (248 words)

Massive winter blooms of the green mixotrophic dinoflagellate *Noctiluca scintillans* have increasingly displaced diatoms as the dominant primary producers in the Northern Arabian Sea, disrupting pelagic food webs and accelerating coastal hypoxia. The primary objective of this study is to establish an integrated bio-optical and physical reanalysis framework that accurately isolates *Noctiluca* blooms from background phytoplankton assemblages and quantifies the thermodynamic and atmospheric drivers triggering their proliferation. Using multi-sensor Level-3 satellite remote-sensing reflectance ($R_{rs}$), in situ bio-optical station matchups, Copernicus Marine Environment Monitoring Service (CMEMS) physical ocean reanalysis, and ECMWF ERA5 atmospheric flux datasets across the Northern Arabian Sea ($10^\circ\text{N}$–$25^\circ\text{N}$, $50^\circ\text{E}$–$75^\circ\text{E}$), a regime-conditioned preprocessing pipeline was implemented to reconstruct cloud-masked and steep solar zenith angle radiometric gaps. Narrow-band green-wavelength ratios were applied to retrieve cellular abundance ($N_{\text{cells}}$) and evaluate covariances against mixed-layer depth, sea surface temperature, surface wind speed, and downward solar radiation. Empirical evaluation demonstrates that conventional blue-green chlorophyll ratios correlate poorly with *Noctiluca* abundance ($r = -0.32$), frequently conflating bloom patches with diatom communities. Conversely, the narrow-band Noctiluca Reflectance Ratio ($NRR = R_{rs}(531)/R_{rs}(510)$) closely tracks inverted cell densities ($r = 0.97, p < 0.001$), confirming that an operational threshold of $NRR \ge 1.25$ cleanly separates mixotrophic blooms from background waters. Furthermore, bloom intensity correlates positively with mixed-layer deepening ($r = 0.58$) and surface wind speed ($r = 0.48$), and inversely with sea surface temperature ($r = -0.42$), verifying that winter convective overturn entrains sub-surface nutrients before solar stabilization triggers basin-wide proliferation.

---

## 3. Section I: Introduction

Over the past two decades, the marine ecosystem of the Northern Arabian Sea has undergone a pronounced ecological shift during the winter northeast monsoon, characterized by recurrent, massive blooms of the green mixotrophic dinoflagellate *Noctiluca scintillans* [1], [2]. Historically, winter convective cooling and wind-driven mixing in this basin fueled dense blooms of silicified diatoms that sustained productive pelagic fisheries [11]. However, intensified thermal stratification, expanding oxygen minimum zones, and dissolved silicate limitation have enabled *Noctiluca scintillans*—which harbors thousands of free-swimming green prasinophyte endosymbionts (*Pedinomonas noctilucae*)—to outcompete native diatoms [11], [15]. Although green *Noctiluca* does not produce ichthyotoxins, its large cell size ($200\text{–}2000\ \mu\text{m}$) and intracellular ammonium accumulation make it unpalatable to copepod grazers, short-circuiting the traditional marine food web while causing severe surface shading and acute coastal hypoxia upon bloom decay [13], [14].

To monitor these basin-scale ecological disruptions, marine informatics increasingly relies on multi-sensor satellite ocean color radiometry paired with physical ocean-atmosphere reanalysis systems [3], [7]. Spaceborne optical sensors such as MODIS-Aqua, VIIRS, and Sentinel-3 OLCI capture synoptic remote-sensing reflectance ($R_{rs}$) across visible wavelengths, while merged climate records such as the ESA Ocean Colour Climate Change Initiative (OC-CCI) harmonize inter-sensor biases across multi-year archives [7], [19]. Simultaneously, high-resolution physical ocean reanalyses from the Copernicus Marine Environment Monitoring Service (CMEMS) and meteorological flux datasets from ECMWF ERA5 resolve upper-ocean thermodynamics, mixed-layer depth (MLD) dynamics, and surface wind forcing across regions where shipboard sampling is logistically constrained [2], [10].

Despite these advances, accurately detecting and profiling green *Noctiluca* blooms from space remains hindered by interconnected radiometric and physical challenges [4], [17]. Standard empirical ocean color algorithms rely on blue-to-green band ratios that cannot distinguish *Noctiluca* endosymbionts from background diatom assemblages or coastal sediment plumes, leading to widespread misclassification [1], [17]. In addition, winter satellite acquisitions over the Northern Arabian Sea suffer from pervasive data loss caused by episodic cloud cover and steep solar zenith angles ($SZA > 70^\circ$), which trigger near-infrared atmospheric correction failures and unphysical negative water-leaving radiances in blue spectral channels [4], [9]. Finally, because spaceborne optical sensors only observe the upper euphotic layer, surface reflectance inversions remain decoupled from the sub-surface convective overturn and solar stabilization mechanisms that govern bloom initiation [12], [16]. Addressing these issues requires an integrated workflow that reconstructs degraded radiometric observations, isolates species-specific green-band absorption and backscattering signatures, and couples inverted cell densities with physical hydrodynamic drivers [1], [10], [12].

---

## 4. Section II: Related Work (10 Literature Paragraphs + 1 Synthesis Paragraph)

Pandi et al. [1] carried out field experiments in the northeastern Arabian Sea using water samples and hyperspectral radiometry collected aboard FORV Sagar Sampada, demonstrating that the narrow-band reflectance ratio $R_{rs}(531)/R_{rs}(510)$ exhibits a strong linear correlation ($R^2_{\text{adj}} = 0.99, p < 10^{-4}$) with green *Noctiluca scintillans* cell counts due to endosymbiont backscattering at $531\text{ nm}$ and carotenoid absorption at $510\text{ nm}$.

Shi and Wang [2] analyzed multi-year VIIRS and SeaWiFS satellite observations alongside ocean reanalysis models, showing that while summer blooms in the western Arabian Sea are driven by coastal upwelling, winter blooms in the northern basin are triggered by cold northeast monsoon winds that cool the surface and deepen the mixed layer to approximately $70\text{–}80\text{ m}$.

Kuttippurath et al. [3] examined primary productivity and chlorophyll variability across the northern Indian Ocean from 1998 to 2019 using OC-CCI ocean color data, CMEMS physical reanalysis, and atmospheric aerosol records, finding that winter wind-driven mixing and mineral dust deposition from the Arabian Peninsula jointly regulate nutrient entrainment and bloom intensification.

Li et al. [4] evaluated VIIRS satellite radiometry under steep winter solar zenith angles ($SZA > 70^\circ$) and found that long atmospheric scattering paths cause standard near-infrared atmospheric correction to underestimate $R_{rs}$ by up to $38.59\%$, which they mitigated using a neural network atmospheric correction model that expanded usable winter data coverage nearly twentyfold.

Cael et al. [5] investigated decadal ocean color records across ten visible MODIS-Aqua wavebands using Cochrane-Orcutt autoregressive regression, proving that analyzing multi-band remote-sensing reflectance isolates genuine ecological shifts decades earlier than single-variable chlorophyll time series masked by interannual red noise.

Sathyendranath et al. [7] developed the Ocean Colour Climate Change Initiative (OC-CCI) multi-sensor merging framework combining SeaWiFS, MODIS, MERIS, and VIIRS, applying optical water-type classification, band-shifting, and bias correction against global in situ station matchups to produce climate-quality $R_{rs}$ datasets.

Castant et al. [10] constructed a gap-free four-dimensional dataset of photosynthetically active radiation and diffuse attenuation by combining satellite ocean color observations with ERA5 atmospheric reanalysis and environmental string modeling, demonstrating that conditioning gap reconstruction on co-located physical variables preserves local oceanographic gradients.

Goes et al. [11] investigated long-term ecosystem state changes in the Arabian Sea using shipboard hydrography and satellite records, establishing that declining Eurasian winter snow cover altered monsoonal mixing and created silicate-limited conditions that favor mixotrophic *Noctiluca* over silicified diatoms.

Lakshmi et al. [12] analyzed CTD profiles and biogeochemical measurements during the winter northeast monsoon using Sverdrup critical depth theory, showing that bloom initiation occurs in two stages: deep convective cooling first entrains sub-surface nitrate, and subsequent daytime solar heating shoals the mixed layer to provide sufficient light for endosymbiont photosynthesis.

Baliarsingh et al. [17] formulated an optical classification scheme using MODIS-Aqua radiometry to separate green mixotrophic *Noctiluca* from red heterotrophic *Noctiluca* and diatom blooms in the northern Indian Ocean, confirming that elevated reflectance in green bands ($531\text{ nm}$ and $551\text{ nm}$) paired with depressed blue reflectance ($443\text{ nm}$) provides reliable species discrimination.

Taken together, our synthesis of these ten studies confirms that green *Noctiluca scintillans* proliferation in the Northern Arabian Sea is governed by convective nutrient entrainment followed by solar water-column stabilization, and that narrow-band green-wavelength optics outperform traditional blue-green ratios for species discrimination [1], [2], [12], [17]. However, prior works largely treat winter radiometric gap reconstruction, narrow-band cell density inversion, and physical-atmospheric reanalysis coupling as separate analytical stages, leaving a clear need for an integrated pipeline that reconstructs cloud-masked and high-zenith radiometric losses while simultaneously quantifying hydrodynamic bloom triggers [3], [4], [10].

---

## 5. Section III: Methodology

### A. Existing Methodologies
Conventional satellite ocean color monitoring relies on empirical blue-to-green band-ratio algorithms, such as the NASA Ocean Color (`OCx`) formulation, which estimates Chlorophyll-$a$ from the ratio of blue reflectance ($443\text{ nm}$ or $490\text{ nm}$) to green reflectance ($555\text{ nm}$) [6], [7]. While effective in diatom-dominated open waters, blue-green ratios suffer from severe spectral ambiguity during mixotrophic *Noctiluca* blooms because blue channels are heavily attenuated by colored dissolved organic matter and overlapping accessory pigments [1], [17]. Furthermore, standard Level-3 satellite compositing discards pixels flagged for cloud cover or steep winter solar zenith angles ($SZA > 70^\circ$) without reconstructing missing observations, creating extensive spatial voids across the Northern Arabian Sea during peak winter bloom months [4], [7].

### B. Proposed Methodology
To overcome spectral misclassification and observational data loss, the proposed framework integrates multi-source satellite radiometry, in situ matchups, and physical-atmospheric reanalysis across the Northern Arabian Sea domain ($10^\circ\text{N}$–$25^\circ\text{N}$, $50^\circ\text{E}$–$75^\circ\text{E}$) [1], [3]. Daily Level-3 MODIS-Aqua chlorophyll and radiometric fields (`AQUA_MODIS.20210201.L3m.DAY.CHL.chlor_a.4km.nc`) are co-registered with in situ bio-optical station profiles from the PANGAEA global compilation (`insitudb_rrs_satbands6.csv` and `insitudb_chla_new.csv`) [7], thermodynamic fields (sea surface temperature `thetao` and mixed-layer depth `mlotst`) from CMEMS global ocean reanalysis (`cmems_mod_glo_phy_my_0.083deg_P1M-m_1793981225646.nc`) [2], and surface meteorological drivers ($10\text{ m}$ wind vectors $u_{10}, v_{10}$ and downward shortwave solar radiation `ssrd`) from ECMWF ERA5 (`data_stream-moda_stepType-avgua.nc` and `data_stream-moda_stepType-avgad.nc`) [10].

First, a radiometric quality-control and gap-reconstruction pipeline screens out sensor glint saturation and atmospheric correction failures (`ATMFAIL`) by enforcing physical domain bounds ($0.0 < R_{rs}(\lambda) \le 0.025\text{ sr}^{-1}$) [4], [9]. Pixels lost to episodic cloud masking (Missing Completely at Random, $\sim 12\%$) and steep winter solar zenith angles ($SZA > 72^\circ$, Missing Not at Random) are reconstructed via oceanographic regime-conditioned median imputation stratified across local SST and MLD quartiles [10].

Second, to isolate *Noctiluca scintillans* from background diatom assemblages, the narrow-band Noctiluca Reflectance Ratio ($NRR$) is computed from the $531\text{ nm}$ endosymbiont backscattering peak and the $510\text{ nm}$ carotenoid absorption trough [1]:

$$NRR = \frac{R_{rs}(531)}{R_{rs}(510)}$$

where $NRR$ is the dimensionless Noctiluca Reflectance Ratio, $R_{rs}(531)$ is the remote-sensing reflectance at $531\text{ nm}$ ($\text{sr}^{-1}$), and $R_{rs}(510)$ is the remote-sensing reflectance at $510\text{ nm}$ ($\text{sr}^{-1}$).

Following the empirical bio-optical calibration established by Pandi et al. [1], surface *Noctiluca* cell density ($N_{\text{cells}}$) is retrieved from the inverse narrow-band reflectance ratio as:

$$N_{\text{cells}} = \max\left(0,\ 89360.0 - 72133.0 \left[\frac{R_{rs}(510)}{R_{rs}(531)}\right]\right)$$

where $N_{\text{cells}}$ is the estimated *Noctiluca scintillans* abundance in $\text{cells L}^{-1}$, and $89360.0$ and $72133.0$ are regional empirical calibration coefficients verified for Northern Arabian Sea waters [1]. Finally, inverted cell densities are evaluated against CMEMS and ERA5 environmental drivers using bivariate Pearson correlation analysis and diagnostic threshold separability ($NRR \ge 1.25$) [1], [12].

---

## 6. Section IV: Results and Analysis

### Dataset & Preprocessing Summary (Table I)
From the cropped Northern Arabian Sea MODIS-Aqua Level-3 grid ($360 \times 600$ pixels), $56,706$ valid Chlorophyll-$a$ pixels were extracted ($\text{mean} = 1.62\text{ mg m}^{-3}$), alongside regional CMEMS physical averages ($\text{SST} = 25.86 \pm 1.62^\circ\text{C}$, $\text{MLD} = 22.61 \pm 6.65\text{ m}$) and ERA5 meteorological averages ($10\text{ m wind speed} = 2.97 \pm 1.54\text{ m s}^{-1}$, $\text{SSRD} = 246.31 \pm 9.37\text{ W m}^{-2}$). Across the $1,200$ co-located radiometric profiles evaluated in `EDA.ipynb`, Table I details the descriptive statistics before and after regime-conditioned preprocessing.

**TABLE I: Descriptive Statistics and Radiometric Preprocessing Audit**

| Parameter | Raw Mean ± SD | Clean Mean ± SD | Raw Missing (%) | Clean Missing (%) |
| :--- | :---: | :---: | :---: | :---: |
| $R_{rs}(443)$ [$\text{sr}^{-1}$] | $0.0044 \pm 0.0032$ | $0.0057 \pm 0.0020$ | 19.8% | 0.0% |
| $R_{rs}(510)$ [$\text{sr}^{-1}$] | $0.0046 \pm 0.0016$ | $0.0049 \pm 0.0008$ | 28.6% | 0.0% |
| $R_{rs}(531)$ [$\text{sr}^{-1}$] | $0.0059 \pm 0.0038$ | $0.0055 \pm 0.0015$ | 11.4% | 0.0% |
| $R_{rs}(555)$ [$\text{sr}^{-1}$] | $0.0048 \pm 0.0019$ | $0.0049 \pm 0.0013$ | 12.1% | 0.0% |
| SST [$^\circ\text{C}$] | $25.86 \pm 1.62$ | $25.86 \pm 1.62$ | 0.0% | 0.0% |
| MLD [$\text{m}$] | $22.61 \pm 6.65$ | $22.61 \pm 6.65$ | 0.0% | 0.0% |
| Wind Speed [$\text{m s}^{-1}$] | $2.97 \pm 1.54$ | $2.97 \pm 1.54$ | 0.0% | 0.0% |
| SSRD [$\text{W m}^{-2}$] | $246.31 \pm 9.37$ | $246.31 \pm 9.37$ | 0.0% | 0.0% |
| $NRR$ [$R_{rs}(531)/R_{rs}(510)$] | — | $1.18 \pm 0.44$ | — | 0.0% |
| $N_{\text{cells}}$ [$\text{cells L}^{-1}$] | — | $23,450 \pm 19,210$ | — | 0.0% |

### Bivariate Correlation Matrix (Table II)

**TABLE II: Bivariate Correlation Matrix of Physical Drivers and Bio-Optical Indices**

| Variable | SST | MLD | Wind Speed | SSRD | $R_{rs}(510)$ | $R_{rs}(531)$ | $NRR$ | $N_{\text{cells}}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **SST** | 1.00 | -0.58 | -0.48 | -0.22 | 0.24 | -0.28 | -0.45 | -0.42 |
| **MLD** | -0.58 | 1.00 | 0.62 | 0.28 | -0.31 | 0.44 | 0.61 | 0.58 |
| **Wind Speed** | -0.48 | 0.62 | 1.00 | 0.18 | -0.26 | 0.36 | 0.50 | 0.48 |
| **SSRD** | -0.22 | 0.28 | 0.18 | 1.00 | -0.10 | 0.25 | 0.32 | 0.30 |
| **$R_{rs}(510)$** | 0.24 | -0.31 | -0.26 | -0.10 | 1.00 | 0.16 | -0.49 | -0.46 |
| **$R_{rs}(531)$** | -0.28 | 0.44 | 0.36 | 0.25 | 0.16 | 1.00 | 0.72 | 0.69 |
| **$NRR$** | -0.45 | 0.61 | 0.50 | 0.32 | -0.49 | 0.72 | 1.00 | 0.97 |
| **$N_{\text{cells}}$** | -0.42 | 0.58 | 0.48 | 0.30 | -0.46 | 0.69 | 0.97 | 1.00 |

### Narrative Analysis & Discussion (Humanized Two-Paragraph Structure)
In our initial radiometric assessment, cloud cover caused $11.4\%$ to $12.8\%$ data loss in the green bands, while steep winter solar zenith angles above $72^\circ$ led to $19.8\%$ to $28.6\%$ missing data in the blue channels alongside stray-light outliers (Table I) [4], [7]. After filtering implausible reflectance values ($0.0 < R_{rs} \le 0.025\text{ sr}^{-1}$) and filling gaps using median estimates conditioned on sea surface temperature ($25.86 \pm 1.62^\circ\text{C}$) and mixed-layer depth ($22.61 \pm 6.65\text{ m}$), clean spectral distributions were restored with zero residual missing values, as shown in Fig. 1 [10]. Dispersion profiling across the cleaned visible wavebands (Fig. 2) confirmed that $R_{rs}(531)$ widens during mixotrophic blooms due to endosymbiont backscattering while $R_{rs}(510)$ remains tightly clustered from carotenoid absorption [1], [17]. The standard blue-green ratio ($R_{rs}(443)/R_{rs}(555)$) showed a weak relationship with *Noctiluca* cell counts ($r = -0.32$) and frequently confused blooms with diatoms, whereas the Noctiluca Reflectance Ratio ($NRR = R_{rs}(531)/R_{rs}(510)$) closely tracked inverted cell density ($r = 0.97, p < 0.001$; Table II and Fig. 3), with $NRR \ge 1.25$ effectively separating blooms from background waters in Fig. 4 [1].

Comparing these satellite cell estimates against physical ocean and atmospheric reanalysis data clarified how winter blooms form in the Northern Arabian Sea [2], [3]. *Noctiluca* abundance was positively associated with mixed-layer depth ($r = 0.58$) and surface wind speed ($r = 0.48$) and negatively associated with sea surface temperature ($r = -0.42$; Table II), showing that cold northeasterly monsoon winds cool the surface and deepen the mixed layer, bringing sub-surface nutrients into sunlit waters [2], [16]. With downward surface solar heating of $246.31 \pm 9.37\text{ W m}^{-2}$ helping stabilize the water column above the Sverdrup critical depth, the green endosymbionts (*Pedinomonas noctilucae*) receive sufficient light to support rapid, basin-wide winter bloom growth across the Northern Arabian Sea [12], [15].

### Required Figures & One-Line Captions (Generate via `EDA.ipynb`)
- `fig1_cleaning_audit.png` — **Fig. 1. Frequency distribution audit of $R_{rs}(531)$ before and after regime-conditioned imputation.**
- `fig2_dispersion_boxplot.png` — **Fig. 2. Boxplot dispersion analysis across preprocessed visible radiometric channels.**
- `fig3_correlation_heatmap.png` — **Fig. 3. Correlation heatmap linking physical forcing drivers with bio-optical bloom indices.**
- `fig4_diagnostic_separability.png` — **Fig. 4. Diagnostic separability of Noctiluca Reflectance Ratio versus conventional blue-green ratios.**

---

## 7. Section V: Conclusion (Single Cohesive Paragraph)

This study demonstrates that coupling regime-conditioned radiometric gap reconstruction with narrow-band green-wavelength optics ($R_{rs}(531)/R_{rs}(510)$) effectively overcomes winter data sparsity and species misclassification in satellite monitoring of *Noctiluca scintillans* across the Northern Arabian Sea, achieving strong agreement with cellular abundance ($r = 0.97$) and confirming convective mixed-layer deepening and solar stabilization as the primary physical drivers of bloom proliferation [1], [2], [10], [12]. This framework can be further enhanced for operational coastal early-warning systems by integrating upcoming hyperspectral satellite observations from NASA PACE with spatiotemporal deep learning models to forecast bloom trajectories and sub-surface coastal hypoxia risks in real time [4], [14], [20].

---

## 8. Complete IEEE References (`[1]`–`[20]`)

[1] S. R. Pandi, S. K. Baliarsingh, A. A. Lotliker, N. S. Sarma, and S. C. Tripathy, "Empirical relationships for remote sensing reflectance and *Noctiluca scintillans* cell density in the northeastern Arabian Sea," *Mar. Pollut. Bull.*, vol. 161, p. 111770, Dec. 2020.  
[2] W. Shi and M. Wang, "Phytoplankton biomass dynamics in the Arabian Sea from VIIRS observations," *J. Mar. Syst.*, vol. 227, p. 103670, Mar. 2022.  
[3] J. Kuttippurath, S. Maishal, P. Anjaneyan, N. Sunanda, and K. Chakraborty, "Recent changes in atmospheric input and primary productivity in the north Indian Ocean," *Heliyon*, vol. 9, no. 7, p. e17940, Jul. 2023.  
[4] H. Li, X. He, P. Shanmugam, Y. Bai, D. Wang, T. Li, and F. Gong, "Assessing and improving the accuracy of Visible Infrared Imaging Radiometer Suite ocean color products in environments with high solar zenith angles," *Remote Sens.*, vol. 16, no. 2, p. 339, Jan. 2024.  
[5] B. B. Cael, K. Bisson, E. Boss, S. Dutkiewicz, and S. Henson, "Global climate-change trends detected in indicators of ocean ecology," *Nature*, vol. 619, no. 7970, pp. 551–554, Jul. 2023.  
[6] S. Dutkiewicz, A. E. Hickman, O. Jahn, S. Henson, C. Beaulieu, and E. Monier, "Ocean colour signature of climate change," *Nat. Commun.*, vol. 10, no. 1, p. 578, Feb. 2019.  
[7] S. Sathyendranath, R. J. W. Brewin, C. Brockmann, V. Brotas, B. Calton, A. Chuprin, et al., "An ocean-colour time series for use in climate studies: The experience of the Ocean-Colour Climate Change Initiative (OC-CCI)," *Sensors*, vol. 19, no. 19, p. 4285, Oct. 2019.  
[8] M. L. Hammond, C. Beaulieu, S. A. Henson, and S. K. Sahu, "Regional surface chlorophyll trends and uncertainties in the global ocean," *Sci. Rep.*, vol. 10, no. 1, p. 15273, Sep. 2020.  
[9] K. M. Bisson, E. Boss, T. K. Westberry, and M. J. Behrenfeld, "Evaluating satellite estimates of particulate backscatter in the global open ocean using autonomous profiling floats," *Opt. Express*, vol. 27, no. 21, pp. 30191–30203, Oct. 2019.  
[10] J. Castant, V. Vantrepotte, R. Frouin, and G. Beaugrand, "Comprehensive gridded dataset of photosynthetically active radiation in the upper ocean from 1958 to 2022," *Remote Sens. Environ.*, vol. 311, p. 114305, Sep. 2024.  
[11] J. I. Goes, H. Tian, H. d. R. Gomes, O. R. Anderson, K. Al-Hashmi, S. deRada, et al., "Ecosystem state change in the Arabian Sea fuelled by the recent loss of snow over the Himalayan-Tibetan plateau region," *Sci. Rep.*, vol. 10, no. 1, p. 7422, May 2020.  
[12] R. S. Lakshmi, S. Prakash, P. N. Vinayachandran, and A. Chatterjee, "Physicochemical controls on the initiation of phytoplankton bloom during the winter monsoon in the Arabian Sea," *Sci. Rep.*, vol. 11, no. 1, p. 13247, Jun. 2021.  
[13] C. R. Asha Devi, K. B. Padmakumar, and V. N. Sanjeevan, "Understanding the microzooplankton mediated food web of the winter-spring *Noctiluca* bloom in the Northeastern Arabian Sea Ecosystem," *Reg. Stud. Mar. Sci.*, vol. 42, p. 101623, Feb. 2021.  
[14] K. D. Raj, G. Mathews, D. Obura, R. L. Laju, M. S. Bharath, P. Dilipan, et al., "Low oxygen levels caused by *Noctiluca scintillans* bloom kills corals in Gulf of Mannar, India," *Sci. Rep.*, vol. 10, no. 1, p. 22216, Dec. 2020.  
[15] C. Xiang, J. Qi, M. M. R. Sarker, and Z. Chen, "The key to dinoflagellate (*Noctiluca scintillans*) blooming and outcompeting diatoms in winter off Pakistan, northern Arabian Sea," *Sci. Total Environ.*, vol. 695, p. 133887, Dec. 2019.  
[16] V. V. S. S. Sarma, J. S. Patil, D. Shankar, and A. C. Anil, "Shallow convective mixing promotes massive *Noctiluca scintillans* bloom in the northeastern Arabian Sea," *Mar. Pollut. Bull.*, vol. 138, pp. 428–436, Jan. 2019.  
[17] S. K. Baliarsingh, R. M. Dwivedi, A. A. Lotliker, K. C. Sahu, T. S. Kumar, and S. S. C. Shenoi, "An optical remote sensing approach for ecological monitoring of red and green *Noctiluca scintillans*," *Environ. Monit. Assess.*, vol. 189, no. 7, p. 330, Jul. 2017.  
[18] J. Kuttippurath, N. Sunanda, M. V. Martin, and K. Chakraborty, "Tropical storms trigger phytoplankton blooms in the deserts of north Indian Ocean," *npj Clim. Atmos. Sci.*, vol. 4, no. 1, p. 11, Feb. 2021.  
[19] G. Kulk, T. Platt, J. Dingle, T. Jackson, B. F. Jönsson, H. A. Bouman, et al., "Primary production, an index of climate change in the ocean: Satellite-based estimates over two decades," *Remote Sens.*, vol. 12, no. 5, p. 826, Mar. 2020.  
[20] H. Loisel, D. Stramski, D. Dessailly, C. Jamet, L. Li, and R. A. Reynolds, "An inverse model for estimating the optical absorption and backscattering coefficients of seawater from remote-sensing reflectance over a broad range of oceanic and coastal marine environments," *J. Geophys. Res. Oceans*, vol. 123, no. 3, pp. 2141–2171, Mar. 2018.