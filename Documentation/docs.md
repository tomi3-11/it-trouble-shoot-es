# IT TROUBLESHOOTING EXPERT SYSTEM
## A Knowledge-Based Decision Support System for Hardware, Operating System, and Network Fault Diagnosis

**Institution:** United States International University - Africa (USIU-Africa), Nairobi, Kenya  
**School:** School of Science & Technology  
**Department:** Department of Applied Computer Science  
**Course Code & Name:** APT 3020 UC-Knowledge-Based Systems  
**Assignment Title:** Assignment 4 - Real-World Knowledge-Based System (KBS)  
**Academic Term:** Summer Semester 2026  
**Submission Type:** Group Project Deliverable & Documentation  

---

## Table of Contents
1. [Introduction](#1-introduction)
2. [Problem Identification](#2-problem-identification)
   - 2.1 [Background](#21-background)
   - 2.2 [Problem Statement](#22-problem-statement)
   - 2.3 [Justification](#23-justification)
3. [Project Objectives](#3-project-objectives)
   - 3.1 [General Objective](#31-general-objective)
   - 3.2 [Specific Objectives](#32-specific-objectives)
   - 3.3 [Project Scope](#33-project-scope)
4. [Project Workflow](#4-project-workflow)
5. [Knowledge Acquisition and Representation](#5-knowledge-acquisition-and-representation)
   - 5.1 [Sources of Knowledge](#51-sources-of-knowledge)
   - 5.2 [Knowledge Domain & Schema](#52-knowledge-domain--schema)
   - 5.3 [Justification of Representation Scheme](#53-justification-of-representation-scheme)
6. [Inference Engine and Reasoning Strategy](#6-inference-engine-and-reasoning-strategy)
   - 6.1 [Reasoning Strategy (Forward Chaining)](#61-reasoning-strategy-forward-chaining)
   - 6.2 [Logic Unification using miniKanren](#62-logic-unification-using-minikanren)
   - 6.3 [Direct Relational Logic Queries](#63-direct-relational-logic-queries)
7. [Software Integration & System Architecture](#7-software-integration--system-architecture)
   - 7.1 [System Architecture](#71-system-architecture)
   - 7.2 [Web Application & API Integration](#72-web-application--api-integration)
8. [Technologies Used](#8-technologies-used)
9. [Repository Structure](#9-repository-structure)
10. [Notebook Query Execution Results](#10-notebook-query-execution-results)
11. [Challenges, Limitations & Ethical Considerations](#11-challenges-limitations--ethical-considerations)
    - 11.1 [System Limitations](#111-system-limitations)
    - 11.2 [Development Challenges](#112-development-challenges)
    - 11.3 [Ethical Considerations & Safety](#113-ethical-considerations--safety)
12. [Conclusion](#12-conclusion)
13. [References](#13-references)

---

## 1. Introduction
The IT Troubleshooting Expert System is a Knowledge-Based System (KBS) engineered to deliver automated fault diagnosis, root-cause analysis, and actionable remediation steps for personal computers, laptops, and network infrastructure. Built upon logic programming principles, the system leverages predicate logic unification to assist users and entry-level IT support staff in diagnosing hardware failures, operating system crashes, network connectivity issues, and peripheral errors.

Modern organizational computing environments depend heavily on continuous uptime. When hardware or software faults occur, rapid triage is critical to minimizing operational downtime. By capturing domain knowledge from experienced systems administrators and technical repair documentation into an explicit rule base, this system provides expert-level diagnostic guidance with interactive questionnaire consultations.

---

## 2. Problem Identification

### 2.1 Background
Technical support departments face high volumes of repetitive incident reports involving non-booting computers, RAM memory errors, GPU display anomalies, and network adapter misconfigurations. In many cases, end-users lack the diagnostic expertise required to identify whether a failure stems from a physical component (e.g., power supply failure) or a logical fault (e.g., corrupt driver or operating system crash).

### 2.2 Problem Statement
Manual IT troubleshooting is often inefficient, inconsistent, and highly dependent on human technician availability. Novice support staff frequently spend excessive time performing trial-and-error replacements without a systematic diagnostic methodology. The core challenge addressed by this project is the delay and inconsistency in identifying the precise root causes of IT hardware and software faults.

### 2.3 Justification
Developing a declarative, rule-based expert system provides standardized, instant diagnostic recommendations. By utilizing a formal Knowledge-Based System, organizations can automate Tier-1 support triage, reduce mean-time-to-repair (MTTR), lower operational support costs, and empower non-expert users to resolve routine technical faults safely.

---

## 3. Project Objectives

### 3.1 General Objective
To design, build, and evaluate a fully functional Knowledge-Based System (KBS) using Python logic programming (`kanren`) and FastAPI capable of diagnosing IT equipment faults and providing step-by-step resolution guidance.

### 3.2 Specific Objectives
- Acquire domain knowledge from credible IT technical manuals, support guidelines, and sysadmin heuristics.
- Model domain knowledge using JSON rule bases and relational tuple representation schemes.
- Implement a declarative inference engine utilizing relational pattern matching and unification in `kanren`.
- Construct a FastAPI backend with interactive web questionnaire frontend for symptom entry.
- Validate system accuracy, rule coverage, and performance against realistic sample test cases.

### 3.3 Project Scope
The scope encompasses computer fault diagnosis across six key domains:
1. **Hardware:** Power, RAM, GPU, CPU, HDD, Battery
2. **Networking:** DNS, IP Conflict, Gateway
3. **Operating Systems:** BSOD, Bootloop
4. **Performance:** CPU Throttling, Thermal
5. **Peripherals:** USB Controller, Display
6. **Security:** Malware Signals

The system provides diagnostic recommendations and safety precautions but does not perform physical hardware repair automatically.

---

## 4. Project Workflow

The project followed a structured six-stage development lifecycle to ensure systematic engineering of the Knowledge-Based System:

| Stage | Phase Name | Key Activities & Deliverables |
| :--- | :--- | :--- |
| **Stage 1** | Problem Definition | Identify IT support bottleneck, define scope, establish functional requirements. |
| **Stage 2** | Knowledge Acquisition | Extract diagnostic trees from vendor repair manuals, IEEE standards, and sysadmin rules. |
| **Stage 3** | Representation & Rules | Encode symptoms, diagnoses, categories, severity levels, and recommendations as JSON rules & facts. |
| **Stage 4** | Inference Engine Dev | Implement unification logic using `kanren` in `app/engine.py` and `app/consultation.py`. |
| **Stage 5** | System Testing & Eval | Execute test suites across FastAPI endpoints & notebook cells, verify accuracy and unmatched symptom handling. |
| **Stage 6** | Documentation & Report | Compile technical report, build presentation slides, package source repository. |

---

## 5. Knowledge Acquisition and Representation

### 5.1 Sources of Knowledge
Domain knowledge was acquired from authoritative sources including CompTIA A+ Hardware Diagnostic Manuals, Dell and HP Field Service Repair Guides, ITIL v4 Service Desk Best Practices, and expert sysadmin troubleshooting trees.

### 5.2 Knowledge Domain & Schema
Knowledge is stored as modular JSON rule files in `knowledge/representation/` (e.g., `hardware_rules.json`, `networking_rules.json`) and loaded into relational facts via `app/loader.py`. The schema defines:
1. **`symptoms`:** List of observable conditions (e.g., `no_power`, `continuous_beeping`).
2. **`diagnosis`:** Unified fault mode mapped from matching symptom combinations.
3. **`recommendations`:** Step-by-step remediation action plan.

### 5.3 Justification of Representation Scheme
Declarative relational facts and production rules were chosen over procedural code because declarative representation decouples domain knowledge from execution logic. This ensures high modularity, allowing new symptoms and diagnostic rules to be added without modifying the inference engine.

---

## 6. Inference Engine and Reasoning Strategy

### 6.1 Reasoning Strategy (Forward Chaining)
The system employs a data-driven **forward chaining** strategy. Reasoning begins with facts provided by the user (observed symptoms). The engine matches these active symptoms against rule antecedents in the Knowledge Base to derive matching diagnostic conclusions and resolution procedures.

### 6.2 Logic Unification using miniKanren (`kanren`)
Inference is executed using `kanren`, a Python implementation of miniKanren logic programming. The function `display_results(sample_case)` queries relational goals and prints derived diagnoses alongside recommended actions:

```python
# Kanren Relational Query Execution in Notebook
symptom_var = var()
psu_symptoms = run(0, symptom_var, diagnosis(symptom_var, 'Power Supply Failure'))
print(f'Symptoms associated with Power Supply Failure:\n {list(psu_symptoms)}')
# Output: ['no_power', 'power_led_off', 'fan_not_spinning']
```

### 6.3 Direct Relational Logic Queries
In addition to forward diagnostic matching, `kanren` allows direct reverse logic queries. For example, querying which symptoms trigger a `'Power Supply Failure'` unifies `symptom_var` directly across the knowledge base relations without requiring hardcoded loop searches.

---

## 7. Software Integration & System Architecture

### 7.1 System Architecture
The system architecture follows a clean 3-tier structure consisting of the Web / Frontend Layer (FastAPI, Jinja2, HTML5), Inference Engine (`app/engine.py`, `app/consultation.py`), and the Relational Knowledge Base (`knowledge/`):

```
[ Frontend / UI Layer ] (HTML5, Jinja2, FastAPI endpoints in app/main.py & app/api.py)
       │
       ▼
[ Inference & Consultation Engine ] (kanren Logic Unification in app/engine.py)
       │
       ▼
[ Relational Knowledge Base ] (JSON Rule Sets in knowledge/representation/ via app/loader.py)
```

### 7.2 Web Application & API Integration
The web application leverages FastAPI and Uvicorn (`app/main.py`, `app/api.py`) to expose consultation endpoints and render interactive web questionnaires (`app/questionnaire.py`, `index.html`), allowing users to select symptoms, view possible diagnoses, and receive recommended repair actions in real time.

---

## 8. Technologies Used

| Component | Technology / Tool | Role & Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.10+ / 3.13 | Core runtime language for system implementation. |
| **Logic Engine** | `kanren` (miniKanren) | Declarative relational unification and goal solver. |
| **Web Framework** | FastAPI, Uvicorn, Jinja2 | Backend web server, API routing, and HTML template rendering. |
| **Frontend** | HTML5, JavaScript, CSS3 | Web interface and questionnaire frontend (`index.html`). |
| **Data Format** | JSON / Pydantic | Rule definitions and request/response serialization. |

---

## 9. Repository Structure

```
it-trouble-shoot-es/
├── app/
│   ├── api.py            # FastAPI route definitions
│   ├── main.py           # FastAPI application entry point
│   ├── engine.py         # Kanren inference engine logic
│   ├── loader.py         # JSON knowledge base loader
│   ├── consultation.py   # Consultation workflow manager
│   ├── questionnaire.py  # Questionnaire logic
│   └── requirements.txt  # fastapi, uvicorn, kanren, jinja2, pydantic
├── knowledge/
│   ├── acquisition/      # Raw domain knowledge (hardware.json, etc.)
│   └── representation/   # Rule bases (hardware_rules.json, etc.)
├── Frontend/
│   └── frontendcodes/
│       └── index.html    # Main web user interface
└── Documentation/
    ├── IT_Troubleshooting_KBS_Report.pdf
    └── README.md         # Setup & execution instructions
```

---

## 10. Notebook Query Execution Results

The system was evaluated using 4 distinct test cases executed inside the Jupyter notebook environment (`Untitled.ipynb`):

* **TEST CASE 1: Memory & Display Issues**
  - **Symptoms entered:** `['continuous_beeping', 'display_lines']`
  - **Possible Diagnoses:**
    1. RAM Failure $\rightarrow$ **Action:** Reseat or replace the RAM modules.
    2. Graphics Card Failure $\rightarrow$ **Action:** Reconnect or replace the graphics card.
  - **Status:** SUCCESS (Multi-symptom compound diagnosis)

* **TEST CASE 2: Overheating & Security Threat**
  - **Symptoms entered:** `['overheating', 'popup_ads']`
  - **Possible Diagnoses:**
    1. CPU Overheating $\rightarrow$ **Action:** Clean cooling fan and replace thermal paste.
    2. Malware Infection $\rightarrow$ **Action:** Run full antivirus scan and remove threats.
  - **Status:** SUCCESS (Cross-domain Hardware + Security diagnosis)

* **TEST CASE 3: Unknown / Unmatched Symptom**
  - **Symptoms entered:** `['spilled_water_on_keyboard']`
  - **Result:** `"No diagnosis could be made."`
  - **Status:** SUCCESS (Correct fallback for out-of-scope symptom)

* **TEST CASE 4: Direct Relational Logic Query**
  - **Query:** `run(0, symptom_var, diagnosis(symptom_var, 'Power Supply Failure'))`
  - **Derived Symptoms:** `['no_power', 'power_led_off', 'fan_not_spinning']`
  - **Status:** SUCCESS (Reverse goal unification)

---

## 11. Challenges, Limitations & Ethical Considerations

### 11.1 System Limitations
- **Static Rule Base:** The system cannot infer faults outside its pre-programmed rules without explicit KB updates.
- **Symptom Ambiguity:** Overlapping symptoms across different components require detailed user inputs.

### 11.2 Development Challenges
- Structuring miniKanren unification goals to handle multi-symptom combinations efficiently.
- Integrating FastAPI async request handling with synchronous `kanren` goal evaluation.

### 11.3 Ethical Considerations & Safety
- **Electrical & Physical Safety:** Recommendations involving hardware disassembly include explicit warnings regarding high-voltage components (e.g., power supply capacitors).
- **Data Backup Integrity:** Hard drive failure diagnostics advise immediate data backup prior to running intrusive disk recovery commands.

---

## 12. Conclusion
The IT Troubleshooting Expert System successfully demonstrates the application of rule-based logic programming to real-world IT fault diagnosis. By combining `kanren` relational unification with a FastAPI web application and interactive questionnaire interface, the project delivers a transparent, modular, and reliable decision-support system for technical support triage.

---

## 13. References
1. CompTIA. (2024). *CompTIA A+ Core 1 (220-1101) & Core 2 (220-1102) Exam Guide*. CompTIA Press.
2. Byrd, W. E. (2009). *Relational Programming and miniKanren*. Indiana University.
3. Russell, S., & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
4. ITIL Foundation. (2019). *ITIL 4 Edition: IT Service Management Best Practices*. AXELOS.

