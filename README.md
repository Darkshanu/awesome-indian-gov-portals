# 🇮🇳 Awesome Indian Government Portals (JSON + Validator)

[![CI](https://github.com/Darkshanu/awesome-indian-gov-portals/actions/workflows/ci.yml/badge.svg)](https://github.com/Darkshanu/awesome-indian-gov-portals/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Data: JSON](https://img.shields.io/badge/Data-portals.json-blue.svg)](data/portals.json)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

A **verified, machine-readable directory** of official Indian government portals (`.gov.in`, `.nic.in`, and official national institutions) for **Exams & Results, Admit Cards, Jobs, Schemes (Yojana), DBT Payment Tracking, and Digital Documents** — built to help citizens, students, and developers avoid lookalike/scam websites.

> 🌐 **Live Free Hindi Web Portal (with Age Calculator & Photo Size Guide):** [sarkariresulthindi.pages.dev](https://sarkariresulthindi.pages.dev/)
> 📰 **Step-by-Step Hindi Guides:** [apnasarkariresulthindi2026.blogspot.com](https://apnasarkariresulthindi2026.blogspot.com/)

---

## ✨ Why This Repo?
- **Zero Fake Links:** Every entry enforces HTTPS and passes automated domain validation in CI (`verify_portals.py`).
- **Ready for Developers:** Clean structured [`data/portals.json`](data/portals.json) with English + Hindi names, categories, tags, and official URLs.
- **Zero External Dependencies:** Pure Python standard library validator and unit tests.
- **Community Friendly:** Easily contribute your state's official portal via PR — see [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## 🗂️ Quick Directory

### 📝 Exams, Results & Recruitment
| Portal | Category | Official URL |
| --- | --- | --- |
| **SSC** (CGL, CHSL, GD, MTS) | Exams & Jobs | https://ssc.gov.in/ |
| **UPSC** (IAS, NDA, CDS, ESE) | Exams & Jobs | https://upsc.gov.in/ |
| **UPSC Online** (OTR / Apply) | Jobs | https://upsconline.nic.in/ |
| **Railway RRB Apply** | Jobs | https://www.rrbapply.gov.in/ |
| **Indian Railways** (RRB Info) | Results | https://indianrailways.gov.in/ |
| **UPSSSC** (PET & State Exams) | Exams & Results | https://upsssc.gov.in/ |
| **UP Police (UPPRPB)** | Exams & Jobs | https://uppbpb.gov.in/ |
| **IBPS** (Banking PO/Clerk/RRB) | Exams & Results | https://www.ibps.in/ |
| **SBI Careers** | Jobs | https://sbi.co.in/web/careers |
| **NTA** (National Testing Agency) | Admissions | https://nta.ac.in/ |
| **CUET UG / NEET UG / JEE Main** | Admissions | https://cuet.nta.nic.in/ · https://neet.nta.nic.in/ · https://jeemain.nta.nic.in/ |

### 💰 DBT Status Check & Schemes (Yojana)
| Portal | Purpose | Official URL |
| --- | --- | --- |
| **PFMS** | Know Your Payment & DBT Status Tracker | https://pfms.nic.in/ |
| **MyAadhaar (UIDAI)** | Bank Seeding / DBT Status Check | https://myaadhaar.uidai.gov.in/ |
| **NPCI BASE** | Aadhaar Seeding Mapper Status | https://www.npci.org.in/ |
| **DBT Bharat** | Central & State DBT Scheme Directory | https://dbtbharat.gov.in/ |
| **CM KAMAL Yojana (UP)** | Women Entrepreneurship Grant & Loan | https://cmkamal.up.gov.in/ |
| **Ayushman Card (PM-JAY)** | Eligibility, e-KYC & Card Download | https://beneficiary.nha.gov.in/ |
| **PM-KISAN** | Beneficiary Status & e-KYC | https://pmkisan.gov.in/ |
| **myScheme** | Discover Eligible Govt Schemes | https://www.myscheme.gov.in/ |
| **National Scholarship Portal** | Scholarships & OTR | https://scholarships.gov.in/ |

### 🪪 Documents & Career Services
| Portal | Purpose | Official URL |
| --- | --- | --- |
| **DigiLocker** | Digital Marksheets, DL, RC & IDs | https://www.digilocker.gov.in/ |
| **Income Tax e-Filing** | PAN–Aadhaar Link Status | https://www.incometax.gov.in/ |
| **National Career Service (NCS)** | Jobseeker Registration & Job Fairs | https://www.ncs.gov.in/ |
| **Employment News** | Official Weekly Recruitment Alerts | https://employmentnews.gov.in/ |

---

## 💻 Usage (Python / JavaScript)

```bash
# Validate dataset integrity locally
python3 verify_portals.py

# Run unit tests
python3 -m unittest discover -s tests -v
```

```javascript
// Fetch JSON directly in any web app
const res = await fetch(
  "https://raw.githubusercontent.com/Darkshanu/awesome-indian-gov-portals/main/data/portals.json"
);
const { portals } = await res.json();
console.log(portals.filter((p) => p.category === "dbt"));
```

---

## ⚠️ Disclaimer
This repository is an independent open-source directory for educational and public-awareness purposes. Always verify recruitment notices, fees, dates, and scheme rules directly on the respective official government portal. Never share OTPs or banking credentials on unofficial links.

## ⭐ Support & Contributing
Found a missing state exam board or official portal? Open a Pull Request! If this list saves you time, please give it a ⭐ to help more students find verified official links safely.

## 📄 License
Released under the [MIT License](LICENSE) — © 2026 [Darkshanu](https://github.com/Darkshanu).
