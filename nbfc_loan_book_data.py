"""
NBFC Loan Book / AUM Composition Data
Sources: Investor presentations, annual reports, analyst reports (FY25 / latest available)
Compiled: March 2026

Notes:
- All percentages are approximate and based on publicly available data
- Where exact FY25 data was not available from web search, estimates are marked with (E)
- For detailed/exact numbers, refer to respective investor presentation PDFs linked in comments
"""

loan_book_data = {

    # ========================
    # CORPORATE-BACKED / DIVERSIFIED
    # ========================

    "BAF": {
        "name": "Bajaj Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 416661,
        "segments": {
            "Mortgages (incl BHFL)": 31,          # Rs 1,29,461 Cr
            "Urban B2C Loans": 21,                  # Rs 87,696 Cr
            "SME Lending": 12,                      # Rs 50,345 Cr
            "Urban Sales Finance": 7,               # Rs 29,109 Cr
            "Commercial Lending": 7,                # Rs 27,760 Cr
            "Loan Against Securities": 6,           # Rs 25,377 Cr
            "Rural B2C Loans": 5,                   # Rs 21,467 Cr
            "Two & Three Wheeler Finance": 4,       # Rs 17,319 Cr
            "Car Loans": 3,                         # Rs 11,876 Cr
            "Gold Loans": 2,                        # Rs 8,307 Cr
            "Rural Sales Finance": 2,               # Rs 7,944 Cr
        },
        "source": "https://cms-assets.bajajfinserv.in/is/content/bajajfinance/bajaj-finance-q4-fy25-international-investor-Presentationpdf"
    },

    "CIFC": {
        "name": "Cholamandalam Investment & Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 184746,  # Business AUM
        "segments": {
            "Vehicle Finance": 54,                  # Dominant segment ~54% (est from disbursement mix & historical)
            "Loan Against Property (LAP)": 18,      # ~18% based on disbursement growth
            "Home Loans (via CFHL)": 8,             # Growing segment
            "CSEL (Consumer & Small Enterprise)": 8, # New business
            "SME Finance": 5,                       # New business
            "SBPL (Secured Business & Personal)": 4, # New business
            "Others": 3,
        },
        "notes": "Vehicle finance remains dominant at ~54%. New businesses (CSEL, SME, SBPL) capped at ~15% of AUM. Unsecured loans capped at 8-10%.",
        "source": "https://files.cholamandalam.com/Chola_Investor_presentation_Mar_25_d566880270.pdf"
    },

    "MMFS": {
        "name": "Mahindra Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 119673,
        "segments": {
            "Passenger Vehicles": 40,               # Largest segment
            "Commercial Vehicles & CE": 22,         # CV + Construction Equipment
            "Pre-owned Vehicles": 13,
            "Tractors": 12,
            "SME (incl LAP)": 5,                    # Rs 6,148 Cr, growing at 28% YoY
            "Leasing & Others": 8,                  # Non-vehicle portfolio growing 30%
        },
        "notes": "Vehicle finance ~87% of AUM. Non-vehicle portfolio grew 30% YoY. Market leader in tractor financing.",
        "source": "https://www.mahindrafinance.com/investor-relations/financial-information"
    },

    "LTFin": {
        "name": "L&T Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 97000,  # Approximate
        "segments": {
            "Rural Business Finance": 22,           # (E) Largest retail segment
            "Farmer Finance": 18,                   # (E) Growing at 16% YoY
            "Two-Wheeler Finance": 15,              # (E)
            "Home Loans & LAP": 20,                 # (E) Growing at 27% YoY
            "SME Finance": 10,                      # (E)
            "Consumer Finance": 8,                  # (E)
            "Wholesale / Defocused Book": 3,        # Wind-down in progress
            "Others": 4,
        },
        "notes": "Retail book is 97% of total AUM (up from 51% in Q4 FY22). Retail book 28% CAGR FY22-25. Entered gold loan biz via Paul Merchants acquisition.",
        "source": "https://www.ltfinance.com/docs/default-source/investors/investor-presentation-q4fy25.pdf"
    },

    "TataCap": {
        "name": "Tata Capital",
        "as_of": "FY25 (Mar 2025)",
        "total_aum_cr": 221950,
        "segments": {
            "Home Loans": 20,                       # ~31% of retail, retail is 64%
            "Loan Against Property (LAP)": 13,      # ~20% of retail
            "Personal Loans": 8,                    # ~13% of retail
            "CV & Construction Equipment": 5,       # ~7% of retail
            "Two-Wheeler Loans": 3,                 # ~5% of retail
            "Used Car Loans": 3,                    # ~4% of retail
            "Business Loans": 5,                    # ~7% of retail
            "Other Retail": 7,                      # ~13% of retail
            "SME Lending": 24,                      # SME segment
            "Corporate Lending": 12,                # Corporate segment
        },
        "notes": "Post TMFL merger. Retail 64%, SME 24%, Corporate 12%. Third largest diversified NBFC. No single product >20% of total gross loans.",
        "source": "https://www.tatacapital.com/content/dam/tata-capital/pdf/investors-and-financial-reports/annual-reports/24-25/tata-capital-limited.pdf"
    },

    "SUF": {
        "name": "Sundaram Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 51476,
        "segments": {
            "Commercial Vehicles": 46,              # Largest segment (E based on historical ~46%)
            "Cars / Passenger Vehicles": 25,        # (E)
            "Construction Equipment": 11,           # (E)
            "Tractors": 8,                          # (E)
            "Others (incl commercial lending)": 10, # (E)
        },
        "notes": "AUM grew 17% YoY. Primary focus on CV and car financing. Used vehicles ~18% of portfolio.",
        "source": "https://www.sundaramfinance.in/assets/app_docs/investor-info/financial_information/performance_highlights/2024-2025/fy25.pdf"
    },

    "HDB": {
        "name": "HDB Financial Services",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 107262,
        "segments": {
            "Enterprise Lending (MSME/LAP/Gold/SPL)": 39,  # Rs ~42,000 Cr
            "Asset Finance (CV/CE/Tractor)": 38,            # Rs ~40,700 Cr
            "Consumer Finance (CD/2W/Auto/PL)": 23,         # Rs ~24,700 Cr
        },
        "notes": "~73% secured. Enterprise: Business loans, LAP, Gold, SPL. Asset Finance: CV, CE, Tractors. Consumer: Durables, 2W, auto, micro-lending.",
        "source": "https://www.hdbfs.com/investor/Investors-presentation"
    },

    "Poonawalla": {
        "name": "Poonawalla Fincorp",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 35631,
        "segments": {
            "Personal Loans": 25,                   # (E) Including PL Prime
            "Pre-owned Car Finance": 20,            # (E) Key product
            "Loan Against Property (LAP)": 18,      # (E)
            "Business Loans": 15,                   # (E)
            "Supply Chain Finance": 3,              # Declining from 3% to 1%
            "NBFC Lending": 13,                     # Declining from 13% to 9%
            "Others (Gold, CV, Consumer)": 6,       # (E) New products
        },
        "notes": "Secured:Unsecured ~57:43. AUM grew 42.5% YoY. Expanding into gold loans, CV loans, consumer durables. Mid-market segment growing.",
        "source": "https://poonawallafincorp.com/documents/20121/0/Investor+Presentation+Q4+FY+25.pdf"
    },

    "SHTF": {
        "name": "Shriram Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 263190,
        "segments": {
            "Commercial Vehicles (Used + New)": 46, # Largest segment
            "Passenger Vehicles": 21,
            "MSME": 14,
            "Two-Wheelers": 6,
            "Construction Equipment": 5,
            "Gold Loans": 3,                        # (E) Growing segment
            "Personal Loans & Others": 5,           # (E)
        },
        "notes": "Second largest retail NBFC. CV dominated. Yield on advances 16.74%. AUM grew 17% YoY.",
        "source": "https://cdn.shriramfinance.in/sfl-kalam/files/2025-02/SFL_Corporate-Presentation-December-2024.pdf"
    },

    "SBFC": {
        "name": "SBFC Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 8747,
        "segments": {
            "Secured MSME Loans (LAP)": 83,
            "Gold Loans": 17,
        },
        "notes": "100% floating rate. Gold loan share maintained at 15-17%. Average LAP ticket size ~Rs 9 lakh. CRAR 36.1%.",
        "source": "https://www.sbfc.com/investors"
    },

    "ABCLNBFC": {
        "name": "Aditya Birla Finance (NBFC)",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 126351,
        "segments": {
            "Secured Business (LAP/LRD/WCDL/LAS)": 46,  # Rs 57,992 Cr
            "Corporate / Mid-market": 32,                 # Rs 40,760 Cr - TL/WCDL, Structured, Project Finance
            "Personal & Consumer": 12,                    # Rs 15,532 Cr - PL, Consumer Loans
            "Unsecured Business": 10,                     # Rs 12,066 Cr - Supply Chain etc.
        },
        "notes": "NBFC-only AUM (excl HFC Rs 31,053 Cr). ~74% secured. Retail+SME+HNI = 64% of AUM. AUM grew 20% YoY. RoA 2.27%.",
        "source": "ABCL Q4 FY25 Investor Presentation (13 May 2025), pages 17-19"
    },

    "PIEL": {
        "name": "Piramal Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 80689,
        "segments": {
            "Housing Loans": 33,                # Rs 26,661 Cr - Affordable, Mass affluent, Budget
            "Loan Against Property (LAP)": 21,  # Rs 17,180 Cr - LAP+, Secured MSME
            "Wholesale / Real Estate": 11,      # Rs 9,117 Cr - RE, CMML
            "Salaried Personal Loans": 7,       # Rs 5,975 Cr
            "Business Loans (MSME)": 5,         # Rs 4,247 Cr
            "Used Car Finance": 5,              # Rs 4,039 Cr
            "Digital Loans": 4,                 # Rs 2,898 Cr
            "Legacy Book": 9,                   # Rs 6,920 Cr - SRs, AIFs, Land & receivables
            "Others (MFI/LAMF/LAS)": 5,         # Rs 3,653 Cr
        },
        "notes": "Total AUM Rs 80,689 Cr. Retail+Wholesale 2.0 = 91% of AUM. Housing+LAP = 54% (secured retail). Legacy book declining (was 45% in FY22, now 9%). 517 branches.",
        "source": "Investec Model / Piramal Finance Investor Presentation Q4 FY25"
    },

    # ========================
    # AFFORDABLE HFCs
    # ========================

    "Aavas": {
        "name": "Aavas Financiers",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 20420,
        "segments": {
            "Housing Loans": 68,
            "Non-Housing (MSME + LAP)": 32,
        },
        "notes": "AUM crossed Rs 20,000 Cr milestone. Avg ticket size Rs 7.9 lakh. Rajasthan 33% of AUM. CAR 44.5%.",
        "source": "https://www.aavas.in/uploads/pdf/aavasinvestor-presentationq4-fy2025-42953184.pdf"
    },

    "HomeFirst": {
        "name": "Home First Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 12713,
        "segments": {
            "Housing Loans": 84,
            "Loan Against Property (LAP)": 16,
        },
        "notes": "AUM grew 31.1% YoY. LAP share up from 8% in FY21 to 16% in FY25. 68% salaried borrowers. Gujarat ~29% of AUM. ROA 3.5%.",
        "source": "https://homefirstindia.com/files/HomeFirst%20Investor%20Presentation%20Q4FY25.pdf"
    },

    "Aptus": {
        "name": "Aptus Value Housing Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 10865,
        "segments": {
            "Housing Loans": 60,                    # Consolidated basis
            "Non-Housing Loans": 40,                # Consolidated basis
        },
        "notes": "Standalone: HL 71%, NHL 29%. AFIPL subsidiary AUM Rs 2,952 Cr. ROTA 7.44%. GNPA 1.19%. AUM grew 25% YoY.",
        "source": "https://www.aptusindia.com/investors-presentation/"
    },

    "AadharHF": {
        "name": "Aadhar Housing Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 25531,
        "segments": {
            "Housing Loans": 74,
            "Non-Housing (LAP / Micro LAP)": 26,
        },
        "notes": "First low-income HFC to cross Rs 25,000 Cr. AUM grew 21% YoY. Non-HL share rising (was 16.8% in Q3FY25). Avg HL ticket Rs 15L, non-HL Rs 9L. ROTA 4.31%.",
        "source": "https://aadharhousing.com/investor-relations/investor-meet-presentation"
    },

    "IndiaShelter": {
        "name": "India Shelter Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 8189,
        "segments": {
            "Home Loans (Purchase/Construction)": 70,   # (E)
            "Home Improvement / Extension": 10,          # (E)
            "Loan Against Property (LAP)": 20,           # (E)
        },
        "notes": "AUM grew 35% YoY. 38% CAGR FY19-FY25. Targets ~30% growth. GNPA 1.0%. Focus on self-employed informal sector customers.",
        "source": "https://www.indiashelter.in/investor-relations"
    },

    # ========================
    # HFCs
    # ========================

    "LICHF": {
        "name": "LIC Housing Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 307732,
        "segments": {
            "Individual Home Loans": 85,
            "LAP / Non-Housing Retail": 10,         # (E)
            "Project Loans / Developer": 2,         # Declining, Rs 875 Cr
            "LRD / Others": 3,                      # (E)
        },
        "notes": "IHL share risen from 77% (FY20) to 85% (FY25). 89% salaried borrowers. 95.5% retail. Affordable housing target 25% in 2 years. GNPA improved to 2.47%.",
        "source": "https://cdn.lichousing.com/2025/06/f5460df3-investor_update_q4_fy2025.pdf"
    },

    "PNBHF": {
        "name": "PNB Housing Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 80397,
        "segments": {
            "Prime Housing (Metro/Tier-1)": 47,     # ~75% minus emerging/affordable, of retail
            "Emerging Markets Housing": 19,         # Part of 25% high-yield
            "Affordable Housing (Roshni)": 6,       # Rs 5,000 Cr
            "LAP / Non-Housing": 27,                # ~28-29% of portfolio
            "Corporate Book": 1,                    # Shrinking
        },
        "notes": "Retail 99% of portfolio. Affordable+Emerging = 25% of retail, 40% of disbursements. Retail loan book target Rs 1 Lakh Cr by FY27. GNPA 1.08%.",
        "source": "https://www.pnbhousing.com/investors/investor-presentations"
    },

    "CANF": {
        "name": "Can Fin Homes",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 38217,
        "segments": {
            "Housing Loans": 76,                    # Including CRE classification
            "Non-Housing (LAP + CRE)": 24,
        },
        "notes": "By NHB classification: Housing 89%, Non-housing 11%. 70% salaried/professional borrowers. Avg HL ticket Rs 24L. GNPA 0.87%. PAT grew 14% YoY.",
        "source": "https://www.canfinhomes.com/Investor/investorspagecontent/Investor_Presentation"
    },

    "BajajHF": {
        "name": "Bajaj Housing Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 114684,
        "segments": {
            "Home Loans (HL)": 56,
            "Lease Rental Discounting (LRD)": 19,
            "Developer Finance (DF)": 13,
            "Loan Against Property (LAP)": 11,
            "Others": 1,
        },
        "notes": "AUM grew 26% YoY to Rs 1.15 Lakh Cr. HL salaried:self-employed:professional = 85:11:4. GNPA 0.29%. Part of Bajaj Finance consolidated numbers.",
        "source": "https://www.bajajhousingfinance.in/documents/37350/6818897/Investor+Presentation.pdf"
    },

    "ABHF": {
        "name": "Aditya Birla Housing Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 31053,
        "segments": {
            "Home Loans": 55,                       # (E)
            "Loan Against Property (LAP)": 30,      # (E)
            "Others (LRD/Developer)": 15,           # (E)
        },
        "notes": "(E) HFC AUM grew 69% YoY and 16% QoQ. Part of Aditya Birla Capital group. Exact product split not available from web search.",
        "source": "https://www.adityabirlacapital.com/-/media/ABCL/pdf/Quarterly-Results/Q4-FY-25/130525_Q4-FY25-results-investor-deck.ashx"
    },

    # ========================
    # GOLD LOAN NBFCs
    # ========================

    "MUTH": {
        "name": "Muthoot Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 122000,  # Consolidated
        "segments": {
            "Gold Loans": 84,                       # Rs ~1,02,956 Cr standalone gold
            "Microfinance (Belstar)": 9,            # (E) Subsidiary
            "Housing Finance": 3,                   # (E) Subsidiary
            "Vehicle Finance": 2,                   # (E) Subsidiary
            "Personal Loans & Others": 2,           # (E)
        },
        "notes": "Standalone gold loan AUM Rs 1,02,956 Cr (crossed Rs 1 Lakh Cr milestone). Gold loans grew 41% YoY. Consolidated AUM Rs 1,22,000 Cr. S&P upgraded to BB+.",
        "source": "https://www.muthootfinance.com/investor-presentation"
    },

    "MGFL": {
        "name": "Manappuram Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 43300,   # Approximate consolidated
        "segments": {
            "Gold Loans": 59,                       # Rs ~25,586 Cr consolidated gold
            "Microfinance (Asirvad)": 17,           # Declining from MFI stress
            "Vehicle Finance": 11,
            "MSME / Business Loans": 9,
            "Housing Finance": 4,
        },
        "notes": "Gold loan share increased from 51% (Mar 24) to 59% (Mar 25). MFI book declined (Rs 11,003 Cr to Rs 7,207 Cr). Mgmt targets gold at 75% of portfolio. Non-MFI grew 15.3%.",
        "source": "https://www.manappuram.com/sites/default/files/2025-05/MFL%20IR%20Presentation%20Q4FY2025.V1-2.pdf"
    },

    # ========================
    # MICROFINANCE
    # ========================

    "CREDAG": {
        "name": "CreditAccess Grameen",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 25000,   # Approximate
        "segments": {
            "Microfinance (Group Loans / JLG)": 86, # (E) Core MFI business
            "Retail Finance": 14,                    # Growing - 14.1% of AUM by Q3 FY26
        },
        "notes": "Largest MFI in India. 6.9% market share (gained 70bps in FY25). Retail finance growing to 14%+ of AUM. CRAR 26%. MFI sector faced headwinds in FY25.",
        "source": "https://www.creditaccessgrameen.in/wp-content/uploads/2025/05/CreditAccess-Grameen_Investor-Presentation_Q4_FY-2024-25.pdf"
    },

    "FusionMF": {
        "name": "Fusion Microfinance (Fusion Finance)",
        "as_of": "Q4 FY25 (Mar 2025) (E)",
        "total_aum_cr": 10000,   # (E)
        "segments": {
            "Microfinance (JLG / IGL)": 92,         # (E) Core MFI business
            "Top-up Loans": 5,                       # (E)
            "Others": 3,                             # (E)
        },
        "notes": "(E) Predominantly MFI. Web search unavailable for exact data. JLG loans to women borrowers in rural/semi-urban areas.",
        "source": "Company investor relations page"
    },

    "Spandana": {
        "name": "Spandana Sphoorty Financial",
        "as_of": "Q4 FY25 (Mar 2025) (E)",
        "total_aum_cr": 10500,   # (E)
        "segments": {
            "Microfinance (Group Loans)": 85,        # (E)
            "Two-Wheeler Loans": 5,                  # (E) Diversification
            "MSME / Business Loans": 5,              # (E)
            "Others (Consumer, Gold)": 5,            # (E)
        },
        "notes": "(E) Headquartered in Hyderabad. Diversifying into non-MFI products. Web search unavailable for exact FY25 data.",
        "source": "Company investor relations page"
    },

    "Arman": {
        "name": "Arman Financial Services",
        "as_of": "Q4 FY25 (Mar 2025) (E)",
        "total_aum_cr": 4500,    # (E)
        "segments": {
            "Microfinance (via Namra Finance)": 70,  # (E)
            "MSME Loans": 20,                        # (E)
            "Two-Wheeler Loans": 10,                 # (E)
        },
        "notes": "(E) MFI operations via subsidiary Namra Finance. Growing MSME and 2W segments. Web search unavailable for exact data.",
        "source": "Company investor relations page"
    },

    "FiveStar": {
        "name": "Five Star Business Finance",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 11877,
        "segments": {
            "Small Business Loans (secured by SORP)": 95,  # Self-Occupied Residential Property
            "Others": 5,
        },
        "notes": "~95% secured by SORP (Self-Occupied Residential Property). Avg ticket size Rs 3.86 lakh. Deep Tier 4-6 focus (76% AUM). 729 branches. Not a traditional MFI despite classification.",
        "source": "https://fivestargroup.in/investors/"
    },

    "SatinCC": {
        "name": "Satin Creditcare Network",
        "as_of": "Q4 FY25 (Mar 2025) (E)",
        "total_aum_cr": 9500,    # (E)
        "segments": {
            "Microfinance (JLG Loans)": 80,          # (E)
            "Individual Loans": 8,                    # (E)
            "MSME Loans": 7,                          # (E)
            "Housing Finance (subsidiary)": 3,        # (E)
            "Others": 2,                              # (E)
        },
        "notes": "(E) One of top MFIs. Diversifying beyond group lending. Housing finance via Satin Housing Finance subsidiary. Web search unavailable for exact data.",
        "source": "Company investor relations page"
    },

    # ========================
    # SMALL FINANCE BANKS
    # ========================

    "AUSFB": {
        "name": "AU Small Finance Bank",
        "as_of": "Q4 FY25 (Mar 2025)",
        "total_aum_cr": 115704,  # GLP
        "segments": {
            "Wheels (Vehicle Finance)": 33,         # Rs ~40,000 Cr
            "Mortgages (SBL + Home Loans)": 32,     # Rs ~40,000 Cr
            "Commercial Banking": 25,               # Grew 22% YoY
            "MFI (Microfinance)": 5,                # Rs ~6,200 Cr, declining
            "Gold Loans": 2,                        # Rs ~2,300 Cr
            "Credit Cards + Personal Loans": 3,     # Rs ~2,900 Cr (unsecured)
        },
        "notes": "GLP grew 20% YoY. Secured growth 25.3%, unsecured de-grew 17.6%. Yield on advances 14.4%. Applying for universal bank license.",
        "source": "https://www.aubank.in/QR_Investor-Presentation_Quarter_4-2024_25-Q4FY25-AU-Earnings-Presentation.pdf"
    },

    "EquitasSFB": {
        "name": "Equitas Small Finance Bank",
        "as_of": "Q4 FY25 (Mar 2025) (E)",
        "total_aum_cr": 42000,   # (E)
        "segments": {
            "Small Business Loans (SBL)": 30,        # (E) Largest segment
            "Microfinance / JLG": 15,                # (E) Declining share
            "Vehicle Finance (Used CV)": 20,         # (E) Including 2W
            "Affordable Housing": 12,                # (E)
            "MSE Finance": 10,                       # (E)
            "Gold Loans": 5,                         # (E)
            "Others (PL, Consumer)": 8,              # (E)
        },
        "notes": "(E) Web search unavailable. SBL historically largest segment. Diversified product mix. Focus on used CV, affordable housing, MSE.",
        "source": "Company investor relations page"
    },

    "UjjivanSFB": {
        "name": "Ujjivan Small Finance Bank",
        "as_of": "Q4 FY25 (Mar 2025) (E)",
        "total_aum_cr": 32000,   # (E)
        "segments": {
            "Micro Banking (Group Loans)": 50,       # (E) Historically dominant
            "Affordable Housing": 18,                # (E)
            "MSE (Micro & Small Enterprise)": 12,    # (E)
            "FIG (Financial Institutions Group)": 6, # (E)
            "Personal Loans": 6,                     # (E)
            "Vehicle Loans": 4,                      # (E)
            "Gold Loans & Others": 4,                # (E)
        },
        "notes": "(E) Micro banking historically ~50% of book. Diversifying into housing, MSE, personal loans. Web search unavailable for exact FY25 data.",
        "source": "Company investor relations page"
    },

    "JanaSFB": {
        "name": "Jana Small Finance Bank",
        "as_of": "Q4 FY25 (Mar 2025) (E)",
        "total_aum_cr": 28000,   # (E)
        "segments": {
            "Micro Loans / JLG": 35,                 # (E) Declining share
            "Affordable Housing": 20,                # (E) Growing
            "MSME / Small Business": 18,             # (E) Growing
            "Secured Business Loans": 12,            # (E)
            "Vehicle Finance": 5,                    # (E)
            "Gold Loans & Others": 10,               # (E)
        },
        "notes": "(E) Transitioning from MFI-heavy to diversified. Growing secured book. Web search unavailable for exact FY25 data.",
        "source": "Company investor relations page"
    },
}


# ========================
# SUMMARY PRINT
# ========================
if __name__ == "__main__":
    print("=" * 100)
    print(f"{'NBFC Loan Book / AUM Composition Data':^100}")
    print("=" * 100)
    for ticker, data in loan_book_data.items():
        print(f"\n{'-' * 80}")
        print(f"  {ticker} | {data['name']} | {data['as_of']} | Total AUM: Rs {data.get('total_aum_cr', 'N/A'):,} Cr")
        print(f"{'-' * 80}")
        for segment, pct in data['segments'].items():
            bar = '#' * int(pct / 2)
            print(f"    {segment:<45} {pct:>3}%  {bar}")
        if 'notes' in data:
            print(f"    Notes: {data['notes']}")
    print(f"\n{'=' * 100}")
    print("(E) = Estimated based on known business model / historical data")
    print("For exact data, refer to source links in each entry")
