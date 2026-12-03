"""Manifest rows for the NCR document set (C:\\IITK\\THESIS\\DOCUMENT\\NCR on the user's PC).

Run: python3 pipeline/ncr_manifest.py  -> appends/updates rows in data/manifest.csv (keyed by doc_id).
Legal status is taken from the document's own cover/notification wording where the file name records it;
anything else is marked "Published (status not verified)".
"""
import csv, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAN = ROOT / "data" / "manifest.csv"

# (doc_id, file, title, body, jurisdiction, sector, doc_type, year, horizon, level, legal_status, region)
DL, HR, UP, RJ, NCR, IN = "Delhi", "Haryana NCR", "UP NCR", "Rajasthan NCR", "NCR (all regions)", "India"
ROWS = [
 # ---------------- Delhi / DDA ----------------
 ("dda_mpd2047", "DL_01_MPD2047_Gazette_English.pdf", "Master Plan for Delhi 2047 (Gazette notification, English)", "DDA", "Delhi", "Land use; FAR; TOD; Housing; Environment", "Master plan", 2026, 2047, 5, "Notified (Gazette S.O. 4597(E), 20 Aug 2026)", DL),
 ("dda_mpd2047_lup", "DL_02_MPD2047_LandUsePlan.pdf", "MPD-2047 Land Use Plan (map)", "DDA", "Delhi", "Land use", "Map", 2026, 2047, 5, "Notified with MPD-2047", DL),
 ("dda_mpd2047_tod_x", "DL_03_MPD2047_TOD_Explained.pdf", "MPD-2047 explained: Transit Oriented Development", "DDA", "Delhi", "TOD", "Explainer", 2026, 2047, 9, "Informational", DL),
 ("dda_mpd2047_lp_x", "DL_04_MPD2047_LandPooling_Explained.pdf", "MPD-2047 explained: Land Pooling", "DDA", "Delhi", "Land pooling", "Explainer", 2026, 2047, 9, "Informational", DL),
 ("dda_mpd2047_redev_x", "DL_05_MPD2047_Redevelopment_Explained.pdf", "MPD-2047 explained: Redevelopment of ageing neighbourhoods", "DDA", "Delhi", "Redevelopment", "Explainer", 2026, 2047, 9, "Informational", DL),
 ("dda_mpd2047_narela_x", "DL_06_MPD2047_Narela_Explained.pdf", "MPD-2047 explained: Narela sub-city", "DDA", "Delhi", "Sub-city development", "Explainer", 2026, 2047, 9, "Informational", DL),
 ("dda_mpd2047_uc_x", "DL_07_MPD2047_UC_Regularisation_Explained.pdf", "MPD-2047 explained: Unauthorised colonies regularisation", "DDA", "Delhi", "Unauthorised colonies", "Explainer", 2026, 2047, 9, "Informational", DL),
 ("dda_mpd2047_faq", "DL_MPD2047_FAQs.pdf", "FAQs on MPD-2047", "DDA", "Delhi", "Master plan", "FAQ", 2026, 2047, 9, "Informational", DL),
 ("dda_mpd2021", "DL_08_MPD2021_updated_31Dec2020.pdf", "Master Plan for Delhi 2021 (updated to 31 Dec 2020)", "DDA", "Delhi", "Land use; FAR; TOD; Housing", "Master plan", 2020, 2021, 5, "Superseded by MPD-2047 (Aug 2026); kept for comparison", DL),
 ("dda_ubbl2016", "DL_09_UBBL2016_Compendium_Feb2020.pdf", "Unified Building Bye-Laws for Delhi 2016 (compendium, Feb 2020)", "DDA", "Delhi", "Building byelaws; FAR; Setbacks; Parking; Fire", "Byelaws", 2020, None, 4, "In force (check amendments)", DL),
 ("dda_ubbl_amend_2021", "DL_10_UBBL_Amendment_29Jun2021.pdf", "UBBL 2016 amendment, 29 June 2021", "DDA", "Delhi", "Building byelaws", "Notification", 2021, None, 4, "Notified", DL),
 ("dda_tod_2021", "DL_11_TOD_Policy_Notified_30Jul2021.pdf", "Delhi TOD Policy notified 30 July 2021", "DDA", "Delhi", "TOD", "Policy", 2021, None, 3, "Notified; superseded by TOD Policy Apr 2026", DL),
 ("dda_tod_2026", "DL_12_TOD_Policy_Notified_Apr2026.pdf", "Delhi TOD Policy notified April 2026", "DDA", "Delhi", "TOD", "Policy", 2026, None, 3, "Notified", DL),
 ("dda_tod_charges_2026", "DL_13_TOD_Charges_Regulations_Apr2026.pdf", "DDA Regulations on TOD charges, 6 April 2026", "DDA", "Delhi", "TOD; Fees", "Regulations", 2026, None, 3, "Notified", DL),
 ("dda_res_handbook_2023", "DL_14_Handbook_Residential_Dev_Controls_2023.pdf", "DDA handbook of residential development controls (Jan 2023)", "DDA", "Delhi", "FAR; Coverage; Height; Setbacks", "Handbook", 2023, None, 9, "Informational (based on MPD-2021/UBBL 2016)", DL),
 ("dda_land_policy_2018", "DL_15_LandPolicy_Notified_11Oct2018.pdf", "Delhi Land Pooling Policy, notified 11 Oct 2018", "DDA", "Delhi", "Land pooling", "Policy", 2018, None, 3, "Notified", DL),
 ("dda_land_regs_2018", "DL_16_LandPolicy_Regulations_24Oct2018.pdf", "Delhi Land Pooling Regulations, 24 Oct 2018", "DDA", "Delhi", "Land pooling", "Regulations", 2018, None, 3, "Notified", DL),
 ("dda_tod_regs_draft_2019", "DL_17_TOD_Regulations_Draft_2019.pdf", "Draft TOD Regulations (English), 11 Mar 2019", "DDA", "Delhi", "TOD", "Regulations", 2019, None, 3, "Draft", DL),
 # ---------------- Haryana ----------------
 ("hr_hbc2017", "HR_01_Haryana_Building_Code_2017_upto_13Aug2026.pdf", "Haryana Building Code 2017 (consolidated up to 13 Aug 2026)", "DTCP Haryana", "Haryana", "Building code; FAR; Coverage; Height; Setbacks; Parking; Fire", "Byelaws", 2026, None, 4, "In force (consolidated)", HR),
 ("hr_tod_2016", "HR_02_TOD_Policy_09Feb2016.pdf", "Haryana TOD Policy, 9 Feb 2016", "DTCP Haryana", "Haryana", "TOD", "Policy", 2016, None, 3, "Notified (amended 2017, 2018, 2019)", HR),
 ("hr_tod_am_2017", "HR_03_TOD_Amendment_11Apr2017.pdf", "Haryana TOD Policy amendment, 11 Apr 2017", "DTCP Haryana", "Haryana", "TOD", "Policy", 2017, None, 3, "Notified", HR),
 ("hr_tod_am_2018", "HR_04_TOD_Amendment_26Feb2018.pdf", "Haryana TOD Policy amendment, 26 Feb 2018", "DTCP Haryana", "Haryana", "TOD", "Policy", 2018, None, 3, "Notified", HR),
 ("hr_tod_am_2019", "HR_05_TOD_Amendment_09Mar2019.pdf", "Haryana TOD Policy amendment, 9 Mar 2019", "DTCP Haryana", "Haryana", "TOD", "Policy", 2019, None, 3, "Notified", HR),
 ("hr_tod_rrts_2021", "HR_06_TOD_RRTS_Alignment_04Oct2021.pdf", "TOD policy along RRTS alignment, 4 Oct 2021", "DTCP Haryana", "Haryana", "TOD; RRTS", "Policy", 2021, None, 3, "Notified", HR),
 ("hr_tod_skk_2026", "HR_07_TOD_SKK_Gurugram_Rewari_Bawal_2026.pdf", "TOD along Sarai Kale Khan–Gurugram–Rewari–Bawal RRTS (2026)", "DTCP Haryana", "Haryana", "TOD; RRTS", "Policy", 2026, None, 3, "Notified", HR),
 ("hr_tod_karnal_2026", "HR_08_TOD_Delhi_Karnal_NamoBharat_2026.pdf", "TOD along Delhi–Panipat–Karnal Namo Bharat corridor (2026)", "DTCP Haryana", "Haryana", "TOD; RRTS", "Policy", 2026, None, 3, "Notified", HR),
 ("hr_tod_far_mlu_2019", "HR_09_TOD_FAR_MLU_Clarification_08Aug2019.pdf", "Clarification on FAR and mixed land use under TOD, 8 Aug 2019", "DTCP Haryana", "Haryana", "TOD; FAR; Mixed use", "Clarification", 2019, None, 3, "Issued", HR),
 ("hr_tdr_2021", "HR_10_TDR_Policy_16Nov2021.pdf", "Haryana Transferable Development Rights Policy, 16 Nov 2021", "DTCP Haryana", "Haryana", "TDR; Value capture", "Policy", 2021, None, 3, "Notified", HR),
 ("hr_mlu_2026", "HR_11_Mixed_Land_Use_Policy_02Apr2026.pdf", "Haryana Mixed Land Use Policy, 2 Apr 2026", "DTCP Haryana", "Haryana", "Mixed use", "Policy", 2026, None, 3, "Notified", HR),
 ("hr_ahp_2013", "HR_12_Affordable_Housing_Policy_2013.pdf", "Haryana Affordable Housing Policy 2013", "DTCP Haryana", "Haryana", "Affordable housing", "Policy", 2013, None, 3, "Notified (amended)", HR),
 ("hr_ahp_2019", "HR_13_Affordable_Housing_Policy_2019.pdf", "Haryana Affordable Housing Policy amendment 2019", "DTCP Haryana", "Haryana", "Affordable housing", "Policy", 2019, None, 3, "Notified", HR),
 ("hr_ddjay_2016", "HR_14_DDJAY_APHP_2016.pdf", "Deen Dayal Jan Awas Yojana – Affordable Plotted Housing Policy 2016", "DTCP Haryana", "Haryana", "Affordable housing; Layout", "Policy", 2016, None, 3, "Notified (amended)", HR),
 ("hr_ddjay_2022", "HR_15_DDJAY_Policy_04Aug2022.pdf", "DDJAY policy amendment, 4 Aug 2022", "DTCP Haryana", "Haryana", "Affordable housing", "Policy", 2022, None, 3, "Notified", HR),
 ("hr_nilp_2024", "HR_16_NILP_19Jul2024.pdf", "New Integrated Licensing Policy, 19 Jul 2024", "DTCP Haryana", "Haryana", "Licensing; Layout", "Policy", 2024, None, 3, "Notified", HR),
 ("hr_gh_hd_2013", "HR_17_GH_High_Density_Zones_2013.pdf", "Group housing in high density zones, 2013", "DTCP Haryana", "Haryana", "FAR; Density", "Policy", 2013, None, 3, "Notified", HR),
 ("hr_zoning_am_2017", "HR_18_Zoning_Regulation_Amendment_20Nov2017.pdf", "Zoning regulation amendment, 20 Nov 2017", "DTCP Haryana", "Haryana", "Zoning", "Notification", 2017, None, 3, "Notified", HR),
 ("hr_hdrua_act", "HR_19_HDRUA_Act_1975_and_Rules.pdf", "Haryana Development and Regulation of Urban Areas Act 1975 and Rules 1976", "Govt of Haryana", "Haryana", "Legal; Licensing", "Act", 1975, None, 2, "In force (check amendments)", HR),
 ("hr_psr_act", "HR_20_PSR_Controlled_Areas_Act_1963_and_Rules.pdf", "Punjab Scheduled Roads and Controlled Areas Restriction of Unregulated Development Act 1963 and Rules 1965", "Govt of Haryana", "Haryana", "Legal; Controlled areas; Development plans", "Act", 1963, None, 2, "In force (check amendments)", HR),
 ("hr_fdp_gmuc_2031", "HR_21_GMUC_FDP_2031_Notification.pdf", "Final Development Plan 2031, Gurugram-Manesar Urban Complex (notification)", "DTCP Haryana", "Gurugram", "Land use; Population; Density", "Master plan", 2012, 2031, 5, "Notified (amended)", HR),
 ("hr_fdp_gmuc_am_2025", "HR_22_GMUC_FDP_2031_Amendment_13Jun2025.pdf", "GMUC FDP 2031 amendment, 13 Jun 2025", "DTCP Haryana", "Gurugram", "Land use", "Master plan", 2025, 2031, 5, "Notified", HR),
 ("hr_ddp_gmuc_note", "HR_23_GMUC_DDP_2031_Explanatory_Note.pdf", "GMUC Development Plan 2031 explanatory note", "DTCP Haryana", "Gurugram", "Land use; Population", "Master plan", None, 2031, 5, "Explanatory note (as published)", HR),
 ("hr_fdp_fbd_note", "HR_24_Faridabad_FDP_2031_Explanatory_Note.pdf", "Faridabad Development Plan 2031 explanatory note", "DTCP Haryana", "Faridabad", "Land use; Population", "Master plan", None, 2031, 5, "Explanatory note (as published)", HR),
 ("hr_fdp_fbd_2031", "HR_25_Faridabad_FDP_2031_Notification.pdf", "Faridabad Final Development Plan 2031 (notification/drawing)", "DTCP Haryana", "Faridabad", "Land use", "Map", None, 2031, 5, "Notified", HR),
 ("hr_fdp_sonipat_2031", "HR_26_Sonipat_Kundli_FDP_2031.pdf", "Sonipat-Kundli Final Development Plan 2031", "DTCP Haryana", "Sonipat", "Land use; Population", "Master plan", None, 2031, 5, "Published (status not verified)", HR),
 ("hr_fdp_sonipat_map", "HR_27_Sonipat_Kundli_FDP_2031_Published.pdf", "Sonipat-Kundli FDP 2031 drawing", "DTCP Haryana", "Sonipat", "Land use", "Map", None, 2031, 5, "Published", HR),
 ("hr_fdp_panipat_2021", "HR_28_Panipat_FDP_2021.pdf", "Panipat Final Development Plan 2021", "DTCP Haryana", "Panipat", "Land use; Population", "Master plan", None, 2021, 5, "Published (status not verified)", HR),
 ("hr_fdp_rohtak_2031", "HR_29_Rohtak_FDP_2031.pdf", "Rohtak Final Development Plan 2031 (drawing)", "DTCP Haryana", "Rohtak", "Land use", "Map", None, 2031, 5, "Published", HR),
 ("hr_fdp_rewari_2031", "HR_30_Rewari_FDP_2031_Notification.pdf", "Rewari Final Development Plan 2031 (notification)", "DTCP Haryana", "Rewari", "Land use; Population", "Master plan", None, 2031, 5, "Notified", HR),
 ("hr_fdp_bahadurgarh_2041", "HR_31_Bahadurgarh_FDP_2041.pdf", "Bahadurgarh Final Development Plan 2041", "DTCP Haryana", "Jhajjar", "Land use; Population", "Master plan", None, 2041, 5, "Published (status not verified)", HR),
 ("hr_fdp_palwal_2021", "HR_32_Palwal_FDP_2021_Explanatory_Note.pdf", "Palwal Final Development Plan 2021 explanatory note", "DTCP Haryana", "Palwal", "Land use; Population", "Master plan", None, 2021, 5, "Explanatory note (as published)", HR),
 ("hr_ifdp_prithla_2041", "HR_33_Palwal_Prithla_IFDP_2041.pdf", "Palwal-Prithla Integrated Final Development Plan 2041 (drawing)", "DTCP Haryana", "Palwal", "Land use", "Map", None, 2041, 5, "Published", HR),
 ("hr_fdp_nuh_2031", "HR_34_Nuh_FDP_2031_Notification.pdf", "Nuh Final Development Plan 2031 (notification)", "DTCP Haryana", "Nuh", "Land use; Population", "Master plan", None, 2031, 5, "Notified", HR),
 ("hr_fdp_sohna_2031", "HR_35_Sohna_FDP_2031_Notification.pdf", "Sohna Final Development Plan 2031 (notification)", "DTCP Haryana", "Gurugram", "Land use; Population", "Master plan", None, 2031, 5, "Notified", HR),
 ("hr_fdp_pataudi_2031", "HR_36_Pataudi_HailyMandi_FDP_2031_Explanatory_Note.pdf", "Pataudi-Haily Mandi Development Plan 2031 explanatory note", "DTCP Haryana", "Gurugram", "Land use; Population", "Master plan", None, 2031, 5, "Explanatory note (as published)", HR),
 ("hr_fdp_jhajjar_2031", "HR_37_Jhajjar_FDP_2031.pdf", "Jhajjar Final Development Plan 2031", "DTCP Haryana", "Jhajjar", "Land use; Population", "Master plan", None, 2031, 5, "Published (status not verified)", HR),
 ("hr_fdp_kharkhoda_2041", "HR_38_Kharkhoda_FDP_2041_Explanatory_Note.pdf", "Kharkhoda Final Development Plan 2041 explanatory note", "DTCP Haryana", "Sonipat", "Land use; Population", "Master plan", None, 2041, 5, "Explanatory note (as published)", HR),
 ("hr_fdp_ganaur_2041", "HR_39_Ganaur_FDP_2041.pdf", "Ganaur Final Development Plan 2041", "DTCP Haryana", "Sonipat", "Land use; Population", "Master plan", None, 2041, 5, "Published (status not verified)", HR),
 ("hr_fdp_karnal_2025", "HR_40_Karnal_FDP_2025.pdf", "Karnal Final Development Plan 2025 (drawing)", "DTCP Haryana", "Karnal", "Land use", "Map", None, 2025, 5, "Published", HR),
 ("hr_fdp_dharuhera_2021", "HR_41_Dharuhera_FDP_2021_Amendment_2019.pdf", "Dharuhera Final Development Plan 2021 amendment 2019", "DTCP Haryana", "Rewari", "Land use", "Master plan", 2019, 2021, 5, "Notified", HR),
 ("hr_fdp_farrukhnagar_2031", "HR_42_Farrukhnagar_FDP_2031_Notification.pdf", "Farrukhnagar Final Development Plan 2031 (notification)", "DTCP Haryana", "Gurugram", "Land use; Population", "Master plan", None, 2031, 5, "Notified", HR),
 ("hr_fdp_hodal_2031", "HR_43_Hodal_FDP_2031_Note.pdf", "Hodal Final Development Plan 2031 note", "DTCP Haryana", "Palwal", "Land use; Population", "Master plan", None, 2031, 5, "Published (status not verified)", HR),
 ("hr_fdp_samalkha_2021", "HR_44_Samalkha_FDP_2021_Notification.pdf", "Samalkha Final Development Plan 2021 (notification)", "DTCP Haryana", "Panipat", "Land use; Population", "Master plan", None, 2021, 5, "Notified", HR),
 ("hr_fdp_gohana_2041", "HR_45_Gohana_FDP_2041.pdf", "Gohana Final Development Plan 2041", "DTCP Haryana", "Sonipat", "Land use; Population", "Master plan", None, 2041, 5, "Published (status not verified)", HR),
 ("hr_fdp_taoru_2021", "HR_46_Taoru_FDP_2021_Notification.pdf", "Taoru Final Development Plan 2021 (notification)", "DTCP Haryana", "Nuh", "Land use; Population", "Master plan", None, 2021, 5, "Notified", HR),
 ("hr_srp2021_ch03", "HR_47_Sub_Regional_Plan_Haryana_NCR_2021_Ch03_Policy_Zones.pdf", "Sub-Regional Plan Haryana NCR 2021, Ch 3: Policy zones", "DTCP Haryana", "Haryana NCR", "Regional planning; Policy zones", "Sub-regional plan", None, 2021, 1, "Published (status not verified)", HR),
 ("hr_srp2021_ch17", "HR_48_Sub_Regional_Plan_Haryana_NCR_2021_Ch17_Land_Use.pdf", "Sub-Regional Plan Haryana NCR 2021, Ch 17: Land use", "DTCP Haryana", "Haryana NCR", "Regional planning; Land use", "Sub-regional plan", None, 2021, 1, "Published (status not verified)", HR),
 ("hr_srp2021_ch11", "HR_49_Sub_Regional_Plan_Haryana_NCR_2021_Ch11_Shelter.pdf", "Sub-Regional Plan Haryana NCR 2021, Ch 11: Shelter", "DTCP Haryana", "Haryana NCR", "Regional planning; Housing", "Sub-regional plan", None, 2021, 1, "Published (status not verified)", HR),
 ("hr_esrp2021", "HR_50_Extended_Sub_Regional_Plan_Haryana_2021_Final.pdf", "Final Extended Sub-Regional Plan 2021, Haryana (scan)", "DTCP Haryana", "Haryana NCR", "Regional planning", "Sub-regional plan", None, 2021, 1, "Final (as titled)", HR),
 ("hr_ncr_plan_amend", "HR_51_Haryana_Amendments_to_NCR_Plans_Gurgaon_Faridabad.pdf", "Haryana amendments to NCR development plans (Gurgaon, Faridabad)", "DTCP Haryana", "Haryana NCR", "Land use", "Notification", None, None, 5, "Notified", HR),
 # ---------------- NCRPB ----------------
 ("ncrpb_rp2021_full", "NCR_00_Regional_Plan_2021_Full.pdf", "Regional Plan 2021 for NCR (front matter)", "NCRPB", "NCR", "Regional planning", "Regional plan", 2005, 2021, 1, "Notified (2005); in force until RP-2041 is notified", NCR),
 ("ncrpb_rp2021_ch03", "NCR_01_RP2021_Ch03_Aims_Objectives_PolicyZones.pdf", "Regional Plan 2021, Ch 3: Aims, objectives and policy zones", "NCRPB", "NCR", "Regional planning; Policy zones", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch04", "NCR_02_RP2021_Ch04_Demography_Settlement.pdf", "Regional Plan 2021, Ch 4: Demography and settlement pattern", "NCRPB", "NCR", "Population; Settlement", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch05", "NCR_03_RP2021_Ch05_Economic_Activity.pdf", "Regional Plan 2021, Ch 5: Economic activities", "NCRPB", "NCR", "Economy; Industry", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch06", "NCR_04_RP2021_Ch06_Transport.pdf", "Regional Plan 2021, Ch 6: Transport", "NCRPB", "NCR", "Transport; RRTS", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch11", "NCR_05_RP2021_Ch11_Shelter.pdf", "Regional Plan 2021, Ch 11: Shelter", "NCRPB", "NCR", "Housing", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch12", "NCR_06_RP2021_Ch12_Social_Infrastructure.pdf", "Regional Plan 2021, Ch 12: Social infrastructure", "NCRPB", "NCR", "Community facilities", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch14", "NCR_07_RP2021_Ch14_Environment.pdf", "Regional Plan 2021, Ch 14: Environment", "NCRPB", "NCR", "Environment", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch17", "NCR_08_RP2021_Ch17_Regional_Landuse.pdf", "Regional Plan 2021, Ch 17: Regional land use", "NCRPB", "NCR", "Land use", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch19", "NCR_09_RP2021_Ch19_Implementation.pdf", "Regional Plan 2021, Ch 19: Implementation", "NCRPB", "NCR", "Governance; Process", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_ch02", "NCR_10_RP2021_Ch02_The_Region.pdf", "Regional Plan 2021, Ch 2: The region", "NCRPB", "NCR", "Regional planning", "Regional plan", 2005, 2021, 1, "Notified (2005)", NCR),
 ("ncrpb_rp2021_addendum", "NCR_11_RP2021_Addendum_Additional_Areas.pdf", "Regional Plan 2021 addendum for additional areas", "NCRPB", "NCR", "Regional planning; Land use", "Regional plan", None, 2021, 1, "Published (status not verified)", NCR),
 ("ncrpb_rp2041_annex", "NCR_12_Draft_RP2041_Policy_Data_Annexures.pdf", "Draft Regional Plan 2041: policy and data annexures", "NCRPB", "NCR", "Regional planning; Data", "Regional plan", 2021, 2041, 1, "Draft", NCR),
 ("ncrpb_rp2021_salient", "NCR_13_RP2021_Salient_Features.pdf", "Regional Plan 2021 salient features", "NCRPB", "NCR", "Regional planning", "Summary", None, 2021, 9, "Informational", NCR),
 # ---------------- Rajasthan ----------------
 ("bida_bkt_mp", "RJ_01_BIDA_Greater_Bhiwadi_BKT_Master_Plan_Report.pdf", "Greater Bhiwadi (BKT) Master Plan report", "BIDA", "Alwar/Khairthal-Tijara", "Land use; Population; Industry", "Master plan", None, None, 5, "Published (status not verified)", RJ),
 ("bida_snb_mp", "RJ_02_BIDA_SNB_Shahjahanpur_Neemrana_Behror_Master_Plan_Report.pdf", "SNB (Shahjahanpur-Neemrana-Behror) Master Plan report", "BIDA", "Alwar/Kotputli-Behror", "Land use; Population; Industry", "Master plan", None, None, 5, "Published (status not verified)", RJ),
 ("bida_tijara_mp", "RJ_03_BIDA_Tijara_New_Township_Report.pdf", "Tijara new township report", "BIDA", "Khairthal-Tijara", "Land use; Township", "Master plan", None, None, 5, "Published (status not verified)", RJ),
 ("bida_bkt_zdp", "RJ_04_BIDA_BKT_ZDP_Report.pdf", "BKT Zonal Development Plan report", "BIDA", "Khairthal-Tijara", "Land use; Zonal plan", "Zonal plan", None, None, 6, "Published (status not verified)", RJ),
 ("bida_snb_zdp_2025", "RJ_05_BIDA_SNB_ZDP_Final_Report_Dec2025.pdf", "SNB Zonal Development Plan final report, Dec 2025", "BIDA", "Kotputli-Behror", "Land use; Zonal plan", "Zonal plan", 2025, None, 6, "Final report (as titled)", RJ),
 ("bida_bbl_2021", "RJ_06_BIDA_Model_Building_Bye_Laws_2021.pdf", "BIDA Model Building Bye-Laws 2021", "BIDA", "BIDA area", "Building byelaws; FAR; Setbacks; Parking", "Byelaws", 2021, None, 4, "Published (check Rajasthan Model Building Regulations 2025)", RJ),
 ("rj_rui_act_1959", "RJ_07_Rajasthan_Urban_Improvement_Act_1959.pdf", "Rajasthan Urban Improvement Act 1959 (Hindi/English scan)", "Govt of Rajasthan", "Rajasthan", "Legal; Urban planning", "Act", 1959, None, 2, "In force (check amendments)", RJ),
 ("rj_township_2010", "RJ_08_Rajasthan_Township_Policy_2010_Updated.pdf", "Rajasthan Township Policy 2010 (updated)", "Govt of Rajasthan (UDH)", "Rajasthan", "Township; Layout; Affordable housing", "Policy", 2010, None, 3, "Superseded by Township Policy 2024 (check)", RJ),
 ("rj_luc_rules_2010", "RJ_09_Rajasthan_Urban_Area_Land_Use_Change_Rules_2010.pdf", "Rajasthan Urban Areas (Change of Land Use) Rules 2010", "Govt of Rajasthan (UDH)", "Rajasthan", "Land-use change; Fees", "Rules", 2010, None, 3, "In force (amended 2021)", RJ),
 ("rj_agland_rules_2012", "RJ_10_Rajasthan_Agricultural_Land_NonAg_Use_Rules_2012.pdf", "Rajasthan Agricultural Land (Non-agricultural Use) Rules 2012", "Govt of Rajasthan", "Rajasthan", "Land-use change; Fees", "Rules", 2012, None, 3, "In force (check amendments)", RJ),
 ("rj_lps_act_2016", "RJ_11_Rajasthan_Land_Pooling_Schemes_Act_2016.pdf", "Rajasthan Land Pooling Schemes Act 2016", "Govt of Rajasthan", "Rajasthan", "Land pooling", "Act", 2016, None, 2, "In force", RJ),
 ("rj_ahp_2009", "RJ_12_Rajasthan_Affordable_Housing_Policy_2009.pdf", "Rajasthan Affordable Housing Policy 2009", "Govt of Rajasthan (UDH)", "Rajasthan", "Affordable housing", "Policy", 2009, None, 3, "Published (status not verified)", RJ),
 ("rj_cmjay_2015", "RJ_13_Rajasthan_CM_Jan_Awas_Yojana_2015.pdf", "Mukhyamantri Jan Awas Yojana 2015", "Govt of Rajasthan (UDH)", "Rajasthan", "Affordable housing", "Policy", 2015, None, 3, "Published (status not verified)", RJ),
 ("rj_subdiv_rules_1975", "RJ_14_Rajasthan_Subdivision_Reconstitution_Rules_1975.pdf", "Rajasthan Sub-division and Reconstitution of Plots Rules 1975", "Govt of Rajasthan", "Rajasthan", "Layout; Plots", "Rules", 1975, None, 3, "In force (check amendments)", RJ),
 ("rj_township_2024", "RJ_15_Rajasthan_Township_Policy_2024_Notification.pdf", "Rajasthan Township Policy 2024 (notification)", "Govt of Rajasthan (UDH)", "Rajasthan", "Township; Layout; Affordable housing", "Policy", 2024, None, 3, "Notified", RJ),
 ("rj_lps_rules_2020", "RJ_16_Rajasthan_Land_Pooling_Schemes_Rules_2020.pdf", "Rajasthan Land Pooling Schemes Rules 2020", "Govt of Rajasthan", "Rajasthan", "Land pooling", "Rules", 2020, None, 3, "Notified", RJ),
 ("rj_land_allot_2025", "RJ_17_Rajasthan_Land_Allotment_Policy_2025.pdf", "Rajasthan Land Allotment Policy 2025", "Govt of Rajasthan (UDH)", "Rajasthan", "Land allotment", "Policy", 2025, None, 3, "Notified", RJ),
 ("rj_luc_amend_2021", "RJ_18_Rajasthan_Land_Use_Change_Rules_Amendment_2021.pdf", "Change of Land Use Rules amendment 2021", "Govt of Rajasthan (UDH)", "Rajasthan", "Land-use change", "Rules", 2021, None, 3, "Notified", RJ),
 # ---------------- Uttar Pradesh (state + NCR authorities) ----------------
 ("up_mbr_ida_2026", "UP_01_Model_Building_Regulations_Industrial_Dev_Authorities_2026_English.pdf", "UP Model Building Regulations 2026 for Industrial Development Authorities (English)", "Govt of Uttar Pradesh (IIDD)", "Uttar Pradesh", "Building regulations; FAR; Setbacks; Parking", "Byelaws", 2026, None, 4, "Published (GO; applies to Noida, Greater Noida, YEIDA)", UP),
 ("up_mbr_ida_2026_hi", "UP_02_Model_Building_Regulations_Industrial_Dev_Authorities_2026_GO_Hindi.pdf", "UP Model Building Regulations 2026 for Industrial Development Authorities (Hindi GO)", "Govt of Uttar Pradesh (IIDD)", "Uttar Pradesh", "Building regulations", "Byelaws", 2026, None, 4, "Published (GO)", UP),
 ("up_township_2023", "UP_03_UP_Township_Policy_2023_English.pdf", "UP Township Policy 2023 (English)", "Govt of Uttar Pradesh", "Uttar Pradesh", "Township; Layout", "Policy", 2023, None, 3, "Notified", UP),
 ("up_township_2023_hi", "UP_04_UP_Township_Policy_2023_Hindi_GO.pdf", "UP Township Policy 2023 (Hindi GO)", "Govt of Uttar Pradesh", "Uttar Pradesh", "Township; Layout", "Policy", 2023, None, 3, "Notified", UP),
 ("up_bbl_2025_prf3", "UP_05_Model_Building_Byelaws_Dev_Authorities_2025_PRF3.pdf", "UP Model Building Bye-laws 2025 for development authorities (PRF-3 edition)", "Govt of Uttar Pradesh", "Uttar Pradesh", "Building byelaws; FAR; Setbacks; Parking; Fire", "Byelaws", 2025, None, 4, "Published (amended Nov 2025, May 2026)", UP),
 ("up_tod_2022", "UP_06_UP_TOD_Policy_2022.pdf", "UP Transit Oriented Development Policy 2022", "Govt of Uttar Pradesh", "Uttar Pradesh", "TOD", "Policy", 2022, None, 3, "Notified", UP),
 ("up_tod_relax_2023", "UP_07_UP_TOD_Policy_Relaxation_Para_3-2-2_07Jul2023.pdf", "UP TOD Policy relaxation of para 3.2.2, 7 Jul 2023", "Govt of Uttar Pradesh", "Uttar Pradesh", "TOD", "Government order", 2023, None, 3, "Issued", UP),
 ("up_redev_2026", "UP_08_UP_Urban_Redevelopment_Policy_2026.pdf", "UP Urban Redevelopment Policy 2026", "Govt of Uttar Pradesh", "Uttar Pradesh", "Redevelopment", "Policy", 2026, None, 3, "Notified", UP),
 ("up_ahp_2021", "UP_09_UP_Affordable_Housing_Policy_2021.pdf", "UP Affordable Housing Policy 2021", "Govt of Uttar Pradesh", "Uttar Pradesh", "Affordable housing", "Policy", 2021, None, 3, "Notified", UP),
 ("up_tdr_go_2022", "UP_11_UP_TDR_Byelaws_2022_Implementation_GO.pdf", "GO implementing TDR Byelaws 2022", "Govt of Uttar Pradesh", "Uttar Pradesh", "TDR", "Government order", 2022, None, 3, "Issued", UP),
 ("up_tdr_zones_2023", "UP_12_UP_TDR_Sending_Receiving_Zones_GO_2023.pdf", "GO on TDR sending and receiving zones, 2023", "Govt of Uttar Pradesh", "Uttar Pradesh", "TDR", "Government order", 2023, None, 3, "Issued", UP),
 ("up_bbl_am_2026", "UP_13_UP_Byelaws_2025_Amendment_Notification_16May2026.pdf", "Building Bye-laws 2025 amendment notification, 16 May 2026", "Govt of Uttar Pradesh", "Uttar Pradesh", "Building byelaws", "Notification", 2026, None, 4, "Notified", UP),
 ("up_bbl_clar_2026", "UP_14_UP_Byelaws_2025_Clarifications_18Jun2026.pdf", "Building Bye-laws 2025 clarifications, 18 Jun 2026", "Govt of Uttar Pradesh", "Uttar Pradesh", "Building byelaws", "Clarification", 2026, None, 4, "Issued", UP),
 ("up_bbl_am_2025", "UP_15_UP_Byelaws_2025_Amendment_21Nov2025.pdf", "Building Bye-laws 2025 amendment, 21 Nov 2025", "Govt of Uttar Pradesh", "Uttar Pradesh", "Building byelaws", "Notification", 2025, None, 4, "Notified", UP),
 ("up_bbl_go_2025", "UP_16_UP_Byelaws_2025_Implementation_GO_07Jul2025.pdf", "GO implementing Building Bye-laws 2025, 7 Jul 2025", "Govt of Uttar Pradesh", "Uttar Pradesh", "Building byelaws", "Government order", 2025, None, 4, "Issued", UP),
 ("up_devfee_2025_am", "UP_17_UP_Development_Fee_Rules_2025_First_Amendment_2026.pdf", "Development Permit Fee Rules 2025, first amendment 2026", "Govt of Uttar Pradesh", "Uttar Pradesh", "Fees", "Rules", 2026, None, 3, "Notified", UP),
 ("up_devfee_2025", "UP_18_UP_Development_Permit_Fee_Rules_2025_English.pdf", "UP Development Permit Fee Rules 2025 (English)", "Govt of Uttar Pradesh", "Uttar Pradesh", "Fees", "Rules", 2025, None, 3, "Notified", UP),
 ("up_lps_go_2019", "UP_19_UP_Land_Pooling_Scheme_GO_2019.pdf", "Land Pooling Scheme GO 2019", "Govt of Uttar Pradesh", "Uttar Pradesh", "Land pooling", "Government order", 2019, None, 3, "Issued", UP),
 ("up_mlu_tod_2014", "UP_20_UP_Mixed_Use_TOD_Zoning_Norms_New_Dev_Areas_2014.pdf", "Mixed use and TOD zoning norms for new development areas, 2014", "Govt of Uttar Pradesh", "Uttar Pradesh", "TOD; Mixed use; Zoning", "Government order", 2014, None, 3, "Issued", UP),
 ("up_gzb_metro_tod_2024", "UP_21_Ghaziabad_Metro_Corridors_TOD_Schedule1_2024.pdf", "Ghaziabad metro corridors TOD Schedule 1, 2024", "Govt of Uttar Pradesh", "Ghaziabad", "TOD", "Notification", 2024, None, 3, "Notified", UP),
 ("up_pfar_committee_2026", "UP_22_UP_Purchasable_FAR_Committee_GO_2026.pdf", "GO on purchasable FAR committee, 2026", "Govt of Uttar Pradesh", "Uttar Pradesh", "FAR; Fees", "Government order", 2026, None, 3, "Issued", UP),
 ("up_petrol_2024", "UP_23_UP_Petrol_Pump_Plot_Size_Standard_2024.pdf", "Petrol pump plot size standard, 2024", "Govt of Uttar Pradesh", "Uttar Pradesh", "Layout", "Government order", 2024, None, 3, "Issued", UP),
 ("up_tod_2022_gda", "UP_24_UP_TOD_Policy_2022_GDA_copy.pdf", "UP TOD Policy 2022 (GDA copy)", "GDA", "Ghaziabad", "TOD", "Policy", 2022, None, 3, "Notified (duplicate of UP_06)", UP),
 ("up_housing_2014", "UP_25_UP_State_Urban_Housing_Habitat_Policy_2014.pdf", "UP State Urban Housing and Habitat Policy 2014", "Govt of Uttar Pradesh", "Uttar Pradesh", "Housing", "Policy", 2014, None, 3, "Published (status not verified)", UP),
 ("gda_compounding_2023", "UP_26_GDA_Compounding_Fees_2023.pdf", "GDA compounding fees 2023", "GDA", "Ghaziabad", "Fees; Process", "Notification", 2023, None, 3, "Issued", UP),
 ("up_constr_manual_2022", "UP_27_UP_Dev_Authorities_Construction_Manual_Nov2022.pdf", "UP development authorities construction manual, Nov 2022 (scan)", "Govt of Uttar Pradesh", "Uttar Pradesh", "Process", "Manual", 2022, None, 9, "Informational", UP),
 ("gnida_mp2041_draft", "UP_G01_Greater_Noida_Draft_Master_Plan_2041.pdf", "Greater Noida Draft Master Plan 2041", "GNIDA", "Greater Noida", "Land use; Population; Industry", "Master plan", None, 2041, 5, "Draft", UP),
 ("gnida_mp2021_rev", "UP_G02_Greater_Noida_Master_Plan_2021_Revision.pdf", "Greater Noida Master Plan 2021 revision (map)", "GNIDA", "Greater Noida", "Land use", "Map", None, 2021, 5, "Published", UP),
 ("gnida_br2010_p1", "UP_G03_Greater_Noida_Building_Regulations_2010_Part1.pdf", "Greater Noida Building Regulations 2010, part 1", "GNIDA", "Greater Noida", "Building regulations; FAR; Setbacks", "Byelaws", 2010, None, 4, "In force (amended; see UP Model Regulations 2026)", UP),
 ("gnida_br2010_p2", "UP_G04_Greater_Noida_Building_Regulations_2010_Part2.pdf", "Greater Noida Building Regulations 2010, part 2", "GNIDA", "Greater Noida", "Building regulations; FAR; Setbacks", "Byelaws", 2010, None, 4, "In force (amended)", UP),
 ("gnida_br2010_p3", "UP_G05_Greater_Noida_Building_Regulations_2010_Part3.pdf", "Greater Noida Building Regulations 2010, part 3", "GNIDA", "Greater Noida", "Building regulations; Parking; Fire", "Byelaws", 2010, None, 4, "In force (amended)", UP),
 ("gnida_br2010_p4", "UP_G06_Greater_Noida_Building_Regulations_2010_Part4.pdf", "Greater Noida Building Regulations 2010, part 4", "GNIDA", "Greater Noida", "Building regulations", "Byelaws", 2010, None, 4, "In force (amended)", UP),
 ("gnida_br2010_am1", "UP_G07_Greater_Noida_BR2010_First_Amendment.pdf", "Greater Noida BR 2010 first amendment", "GNIDA", "Greater Noida", "Building regulations", "Notification", None, None, 4, "Notified", UP),
 ("gnida_br2010_am2", "UP_G08_Greater_Noida_BR2010_Second_Amendment.pdf", "Greater Noida BR 2010 second amendment", "GNIDA", "Greater Noida", "Building regulations", "Notification", None, None, 4, "Notified", UP),
 ("gnida_br2010_am4", "UP_G09_Greater_Noida_BR2010_Fourth_Amendment_2018.pdf", "Greater Noida BR 2010 fourth amendment 2018", "GNIDA", "Greater Noida", "Building regulations", "Notification", 2018, None, 4, "Notified", UP),
 ("noida_mp2031_report", "UP_N01_Noida_Master_Plan_2031_Detail_Report.pdf", "Noida Master Plan 2031 detail report", "Noida Authority", "Noida", "Land use; Population; Industry", "Master plan", None, 2031, 5, "Published (status not verified)", UP),
 ("noida_mp2031_map", "UP_N02_Noida_Master_Plan_2031_Map.pdf", "Noida Master Plan 2031 map", "Noida Authority", "Noida", "Land use", "Map", None, 2031, 5, "Published", UP),
 ("noida_br", "UP_N03_Noida_Building_Regulations_English.pdf", "Noida Building Regulations (English)", "Noida Authority", "Noida", "Building regulations; FAR; Setbacks; Parking", "Byelaws", 2010, None, 4, "In force (amended; see UP Model Regulations 2026)", UP),
 ("noida_br_am_2015_1", "UP_N04_Noida_Building_Regulation_Amendments_2015_1.pdf", "Noida Building Regulation amendments 2015 (set 1)", "Noida Authority", "Noida", "Building regulations", "Notification", 2015, None, 4, "Notified", UP),
 ("noida_br_am_2015_2", "UP_N05_Noida_Building_Regulation_Amendments_2015_2.pdf", "Noida Building Regulation amendments 2015 (set 2)", "Noida Authority", "Noida", "Building regulations", "Notification", 2015, None, 4, "Notified", UP),
 ("noida_br_am_cl24", "UP_N06_Noida_Building_Regulation_Amendment_Clause24.pdf", "Noida Building Regulation amendment, clause 24", "Noida Authority", "Noida", "Building regulations", "Notification", None, None, 4, "Notified", UP),
 ("noida_metro_2031", "UP_N07_Noida_Metro_Plan_2031.pdf", "Noida metro plan 2031 (map)", "Noida Authority", "Noida", "Transport", "Map", None, 2031, 5, "Published", UP),
 ("yeida_mp2041_ph1", "UP_Y01_YEIDA_Master_Plan_2041_Phase1_Full_Report.pdf", "YEIDA Master Plan 2041 Phase 1 full report", "YEIDA", "Yamuna Expressway area", "Land use; Population; Industry", "Master plan", 2024, 2041, 5, "Published (status not verified)", UP),
 ("yeida_mp2031_raya", "UP_Y02_YEIDA_Master_Plan_2031_Phase2_Raya_Report.pdf", "YEIDA Master Plan 2031 Phase 2 (Raya) report", "YEIDA", "Yamuna Expressway area", "Land use; Population", "Master plan", None, 2031, 5, "Published (status not verified)", UP),
 ("yeida_br2010", "UP_Y03_YEIDA_Building_Regulations_2010.pdf", "YEIDA Building Regulations 2010", "YEIDA", "Yamuna Expressway area", "Building regulations; FAR; Setbacks; Parking", "Byelaws", 2010, None, 4, "In force (amended; see UP Model Regulations 2026)", UP),
 # ---------------- National models and standards ----------------
 ("in_mbbl_2016", "IN_01_Model_Building_Bye_Laws_2016_TCPO.pdf", "Model Building Bye-Laws 2016 (MoHUA/TCPO)", "MoHUA / TCPO", "India", "Building byelaws; FAR; Setbacks; Parking; Fire; Environment", "Model byelaws", 2016, None, 8, "Advisory model (adopted by states with changes)", IN),
 ("in_mpd2047_mohua", "IN_03_MPD2047_MoHUA_Gazette_copy.pdf", "MPD-2047 Gazette notification (MoHUA copy, with annexures)", "MoHUA", "Delhi", "Land use; FAR; TOD", "Master plan", 2026, 2047, 5, "Notified (Gazette S.O. 4597(E), 20 Aug 2026)", DL),
 ("in_tod_policy_2017", "IN_04_National_TOD_Policy_2017.pdf", "National Transit Oriented Development Policy 2017", "MoHUA", "India", "TOD", "Policy", 2017, None, 8, "Advisory national policy", IN),
 ("in_sp73_2023", "IN_05_BIS_SP73_2023_Standardized_Development_Building_Regulations.pdf", "BIS SP 73:2023 Standardized Development and Building Regulations", "BIS", "India", "Building regulations; FAR; Setbacks; Parking; Fire", "Standard", 2023, None, 8, "Published standard (advisory)", IN),
 ("in_sp73_delhi", "IN_06_BIS_SP73_Delhi_Standardized_Regulations_2024.pdf", "BIS SP 73 compilation: Delhi standardized regulations 2024", "BIS", "Delhi", "Building regulations", "Standard", 2024, None, 8, "Published standard (advisory)", DL),
 ("in_sp73_haryana", "IN_07_BIS_SP73_Haryana_Standardized_Regulations_2024.pdf", "BIS SP 73 compilation: Haryana standardized regulations 2024", "BIS", "Haryana", "Building regulations", "Standard", 2024, None, 8, "Published standard (advisory)", HR),
 ("in_sp73_up", "IN_08_BIS_SP73_Uttar_Pradesh_Standardized_Regulations_2024.pdf", "BIS SP 73 compilation: Uttar Pradesh standardized regulations 2024", "BIS", "Uttar Pradesh", "Building regulations", "Standard", 2024, None, 8, "Published standard (advisory)", UP),
 ("in_sp73_rajasthan", "IN_09_BIS_SP73_Rajasthan_Standardized_Regulations_2024.pdf", "BIS SP 73 compilation: Rajasthan standardized regulations 2024", "BIS", "Rajasthan", "Building regulations", "Standard", 2024, None, 8, "Published standard (advisory)", RJ),
]

HINDI = {"up_mbr_ida_2026_hi", "up_township_2023_hi", "rj_rui_act_1959", "rj_township_2010", "rj_luc_rules_2010", "rj_agland_rules_2012",
         "rj_ahp_2009", "rj_cmjay_2015", "rj_subdiv_rules_1975", "rj_lps_rules_2020", "up_tod_2022", "up_tod_relax_2023", "up_ahp_2021",
         "up_tdr_go_2022", "up_tdr_zones_2023", "up_bbl_clar_2026", "up_bbl_go_2025", "up_lps_go_2019", "up_mlu_tod_2014", "up_gzb_metro_tod_2024",
         "up_pfar_committee_2026", "up_petrol_2024", "up_housing_2014", "gda_compounding_2023", "up_constr_manual_2022", "noida_br_am_2015_1",
         "noida_br_am_2015_2", "noida_br_am_cl24", "gnida_br2010_am4", "hr_tod_far_mlu_2019", "rj_township_2024", "rj_land_allot_2025", "up_bbl_am_2026"}

def rows():
    pages = ROOT / "data" / "pages"
    for (doc_id, f, title, body, jur, sector, dtype, year, horizon, level, status, region) in ROWS:
        method = "text"
        p = pages / f"{doc_id}.jsonl"
        if p.exists():
            import json
            srcs = [json.loads(l).get("src") for l in open(p, encoding="utf-8")]
            if any(s == "ocr" for s in srcs): method = "text+ocr" if any(s == "text" for s in srcs) else "ocr"
            if dtype == "Map": method = "map"
        yield {"doc_id": doc_id, "file": f, "title": title, "body": body, "jurisdiction": jur, "sector": sector, "doc_type": dtype,
               "year": year or "", "horizon": horizon or "", "language": "Hindi/English" if doc_id in HINDI else "English",
               "status": "core", "method": method, "ocr_lang": "hin+eng" if doc_id in HINDI else "", "level": level,
               "legal_status": status, "region": region, "tagged_by": "manual"}

if __name__ == "__main__":
    existing = list(csv.DictReader(open(MAN, encoding="utf-8")))
    cols = list(existing[0].keys())
    by_id = {r["doc_id"]: r for r in existing}
    for r in rows(): by_id[r["doc_id"]] = r
    with open(MAN, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for r in by_id.values(): w.writerow({c: r.get(c, "") for c in cols})
    print(len(by_id), "rows in", MAN)
