<div align="center">

<!-- Header Banner / Typing SVG Effect -->
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=26&duration=3000&pause=1000&color=2E8B57&center=true&vCenter=true&width=820&lines=Data+Analytics+Learning+Vault+%26+Lab;Mastering+Excel+%E2%80%A2+SQL+%E2%80%A2+Power+BI+%E2%80%A2+Tableau;From+Raw+Spreadsheets+to+Executive+Insights" alt="Typing SVG" />

<p align="center">
  <em>A hands-on, structured documentation repository tracking my journey into Data Analytics—featuring real datasets, formula cheat sheets, data cleaning pipelines, and business visualizations.</em>
</p>

<!-- Tech Stack & Status Badges -->
<p align="center">
  <img src="https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white" alt="Excel" />
  <img src="https://img.shields.io/badge/Google_Sheets-34A853?style=for-the-badge&logo=google-sheets&logoColor=white" alt="Google Sheets" />
  <img src="https://img.shields.io/badge/SQL-Loading...-00758F?style=for-the-badge&logo=mysql&logoColor=white" alt="SQL Upcoming" />
  <img src="https://img.shields.io/badge/Power_BI-Loading...-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" alt="Power BI Upcoming" />
  <img src="https://img.shields.io/badge/Tableau-Loading...-E97627?style=for-the-badge&logo=tableau&logoColor=white" alt="Tableau Upcoming" />
</p>

<p align="center">
  <a href="#-learning-roadmap--live-progress">Roadmap</a> •
  <a href="#-excel-for-data-analysis-10-day-curriculum">Excel Curriculum</a> •
  <a href="#-interactive-formula--chart-vault">Interactive Vault</a> •
  <a href="#-end-to-end-data-cleaning-pipeline">Cleaning Workflow</a> •
  <a href="#-upcoming-modules">Upcoming Modules</a>
</p>

</div>

---

## 🗺️ Learning Roadmap & Live Progress

This repository serves as both my **personal technical knowledge base** and a **reproducible practice lab**. Every module includes cleaned workbooks, formula breakdowns, and visual storytelling exercises.

| Module | Core Focus Areas | Status | Progress |
| :--- | :--- | :---: | :--- |
| **01. Excel & Spreadsheets** | Formulas, Logical Engines, Lookups, Regex, Stats, Cleaning, Pivot Tables, 12+ Charts | ✅ **Completed** | `██████████` **100%** |
| **02. SQL for Data Analysis** | `SELECT`, `JOIN`s, `GROUP BY`, `CASE WHEN`, CTEs (`WITH`), Window Functions | ⏳ **Up Next** | `░░░░░░░░░░` **0%** |
| **03. Power BI** | Power Query ETL, Star Schema Modeling, DAX Measures, Interactive KPI Dashboards | 🔒 **Planned** | `░░░░░░░░░░` **0%** |
| **04. Tableau** | Calculated Fields, Visual Storytelling, Parameters, Interactive Storyboards | 🔒 **Planned** | `░░░░░░░░░░` **0%** |

---

## 📊 Excel for Data Analysis (10-Day Curriculum)

Click on any module below to expand the exact concepts, functions, and workflows covered in my practice files.

<details open>
<summary><b>🟢 Days 1–2: Spreadsheet Foundations & Data Hygiene</b></summary>
<br>

- **Smart Paste Operations:**
  - **Paste Transposed:** Converting vertical columns into horizontal rows (and vice versa) without manual re-entry.
  - **Paste Values Only:** Locking in calculated results so copying formulas across rows doesn't shift relative cell references or overwrite logic.
- **Formatting & Structure:**
  - Applying **Currency (`$`)** and **Percentage (`0.00%`)** number formatting cleanly.
  - **Freezing Panes / Columns** (`View > Freeze`) to keep key identifiers visible while scrolling wide tables.
  - **Splitting Columns** (`Text to Columns` / `SPLIT`) and **Merging Cells** strategically (while knowing when to unmerge for analysis!).
- **Early Introduction to Pivot Tables:** Understanding how to summarize raw tables dynamically without altering source records.

</details>

<details>
<summary><b>🟢 Days 3–4: Core Aggregations, Multi-Criteria Logic & Text Functions</b></summary>
<br>

- **Aggregation & Basic Stats:** `SUM()`, `AVERAGE()`, `COUNT()`, `COUNTA()`, `MIN()`, `MAX()`.
- **Single & Multi-Condition Summaries:**
  - `SUMIF()` & `SUMIFS()` — Summing sales/revenue across multiple filters (e.g., *Category = "Clothing" AND Region = "South"*).
  - `COUNTIF()` & `COUNTIFS()` — Counting records meeting strict multi-column thresholds.
  - `AVERAGEIFS()` — Conditional mean calculations.
- **Modern Lookups:** `VLOOKUP()` vs. `XLOOKUP()` (bidirectional lookup without column index fragility).
- **Text & Date Manipulation:** `LEFT()`, `RIGHT()`, `MID()`, `LEN()`, `TRIM()`, `CONCAT()`, `TEXTJOIN()`, `TODAY()`, and `NOW()`.

</details>

<details>
<summary><b>🟢 Day 5: Pivot Table Architecture & Dynamic Slicing</b></summary>
<br>

- **Pre-Pivot Data Rules:** Unique non-blank headers, zero blank rows/columns, no merged cells, consistent data types, and converting raw ranges into **Official Excel Tables (`Ctrl + T`)** for auto-expanding refreshes.
- **Mastering the 4 Quadrants:**
  - **Rows:** Grouping unique categories, regions, or products vertically.
  - **Columns:** Side-by-side comparisons across time or subcategories.
  - **Values:** Aggregating numeric metrics (`Sum`, `Count`, `Average`).
  - **Filters:** High-level report slicing (`Year`, `Department`, `Status`).

</details>

<details>
<summary><b>🟢 Day 6: Boolean Logic, Conjunctions & Error Shielding</b></summary>
<br>

- **Decision Trees:** `IF()` for binary checks vs. `IFS()` for clean multi-tier grading/bucketing (using `TRUE` as a catch-all fallback).
- **Logical Operators:** Combining `AND()`, `OR()`, and `NOT()` inside conditional statements for complex business eligibility rules.
- **Error Handling:** Wrapping divisions and lookups in `IFERROR(..., 0)` or `IFERROR(..., "NA")` to eliminate `#DIV/0!` and `#N/A` noise before charting.

</details>

<details>
<summary><b>🟢 Day 7: Two-Way Lookups & Regex Pattern Processing</b></summary>
<br>

- **`INDEX()` + `MATCH()`:** Building resilient, direction-independent lookups (`=INDEX(return_range, MATCH(lookup_value, lookup_range, 0))`) that never break when new columns are inserted.
- **Regular Expressions (Regex) in Spreadsheets:**
  - `REGEXEXTRACT()` — Pulling structured IDs or order numbers from messy text strings.
  - `REGEXTEST()` / `REGEXMATCH()` — Validating patterns like email domains or employee ID formats (`^E[0-9]{3}$`).
  - `REGEXREPLACE()` — Stripping non-numeric characters or punctuation in one step.

</details>

<details>
<summary><b>🟢 Day 8: Descriptive & Spread Statistics in Excel</b></summary>
<br>

- **Central Tendency:** `MEDIAN()` (outlier-resistant midpoint) and `MODE()` / `MODE.SNGL()` / `MODE.MULT()` (handling single and tied frequencies).
- **Dispersion & Spread:** Sample vs. Population Variance (`VAR.S()`, `VAR.P()`) and Standard Deviation (`STDEV.S()`, `STDEV.P()`).
- **Distribution Positioning:** `QUARTILE.INC()` (Q1, Median, Q3) and `PERCENTILE.INC()` (e.g., 90th percentile benchmarks).

</details>

<details>
<summary><b>🟢 Day 9: Data Validation & 8-Step Cleaning Workflow</b></summary>
<br>

- **Data Validation:** Building controlled **Dropdown Lists** (`Data > Data Validation`) to prevent manual entry typos.
- **Real-World Messy Dataset Transformation:** Standardized casing (`LOWER()`, `PROPER()`), whitespace removal (`TRIM()`), Regex find-and-replace cleanup, delimiter splitting (`SPLIT()`), missing value imputation (`"NA"`), and safe margin calculation (`IFERROR()`).

</details>

<details>
<summary><b>🟢 Day 10: Data Visualization & Chart Selection Matrix</b></summary>
<br>

Mastered **12+ business chart types**, matching each visual to the exact analytical question:
- **Comparison:** Clustered Column, Stacked Column, 100% Stacked Column, Horizontal Bar Chart.
- **Trends & Volume:** Line Chart, Standard Area Chart, Stacked Area Chart.
- **Relationships & Distributions:** Scatter Plot (correlation), Histogram & Box/Whisker (statistical spread).
- **Part-to-Whole & Hierarchies:** Pie Chart, Treemap, Sunburst Chart.
- **Executive & Specialized Visuals:** **Combo Chart** (Column + Line with Secondary Axis), **Waterfall Chart** (Opening-to-Closing variance bridge), **Radar Chart** (multi-skill/metric comparison), and **Funnel Chart** (stage-wise conversion drop-off).

</details>

---

## 🧪 Interactive Formula & Chart Vault

<details>
<summary><b>⚡ Click to Expand: Copy-Paste Formula Cheat Sheet</b></summary>
<br>

| Use Case | Formula Pattern | Real Example from Lab |
| :--- | :--- | :--- |
| **Multi-Tier Classification** | `=IFS(cond1, val1, cond2, val2, TRUE, fallback)` | `=IFS(AND(E3>5000, E3<=13000), "Mid", E3>13000, "High", TRUE, "Low")` |
| **Multi-Criteria Sum** | `=SUMIFS(sum_range, crit_range1, crit1, ...)` | `=SUMIFS(E2:E36, C2:C36, "Clothing", B2:B36, "South")` |
| **Resilient 2-Way Lookup** | `=INDEX(return_range, MATCH(val, lookup_range, 0))` | `=INDEX(E2:E10, MATCH("Rohan", B2:B10, 0))` |
| **Regex Digit Extraction** | `=REGEXEXTRACT(text, "[0-9]+")` | `=REGEXEXTRACT("Order #4582 Confirmed", "[0-9]+")` → `"4582"` |
| **Regex Non-Digit Strip** | `=REGEXREPLACE(text, "[^0-9]", "")` | `=REGEXREPLACE("ID: 98-76-54", "[^0-9]", "")` → `"987654"` |
| **Zero-Division Guard** | `=IFERROR(numerator / denominator, fallback)` | `=IFERROR(L2/K2, "NA")` |
| **90th Percentile** | `=PERCENTILE.INC(array, k)` | `=PERCENTILE.INC(E2:E10, 0.9)` |

</details>

<details>
<summary><b>📈 Click to Expand: Which Chart Should I Use? (Decision Guide)</b></summary>
<br>

| Analytical Goal | Best Chart Type | Why It Works |
| :--- | :--- | :--- |
| Compare two metrics on **different scales** (e.g., `Sales ($)` vs. `Profit %`) | **Combo Chart (Column + Line)** | Plots volume on the primary axis and percentage trends on a secondary axis. |
| Track **step-by-step bridges** (e.g., `Opening Balance` → `Closing Balance`) | **Waterfall Chart** | Distinguishes positive additions from negative deductions using floating bars. |
| Visualize **stage-wise conversion & drop-off** (`Visits` → `Closed Deals`) | **Funnel Chart** | Immediately exposes pipeline bottlenecks across sequential stages. |
| Compare **nested parent → child hierarchies** (`Category` → `Product`) | **Treemap / Sunburst** | Displays multi-level part-to-whole proportions without needing X/Y axes. |
| Evaluate **4+ standardized metrics** at once (e.g., Analyst Skill Matrix) | **Radar Chart** | Highlights strengths and skill gaps across multiple radial spokes. |
| Show **part-to-whole share** across time without raw volume distortion | **100% Stacked Column** | Normalizes every bar to `100%` to reveal shifting category mix. |

</details>

---

## 🧹 End-to-End Data Cleaning Pipeline (Day 9 Case Study)

One of the core highlights of this repository is a documented **8-step raw-to-ready cleaning workflow** applied to messy B2B client records:

```mermaid
flowchart LR
    A[Raw Messy Table] --> B[1. Resize Rows & Format Grid]
    B --> C["2. Normalize Case<br/>=LOWER(B2)"]
    C --> D["3. Strip Tickers via Regex<br/>Find & Replace"]
    D --> E["4. Clean Names<br/>=PROPER(TRIM(D2))"]
    E --> F["5. Split Composite Fields<br/>=SPLIT(G2, '_')"]
    F --> G["6. Impute Blanks<br/>Replace with 'NA'"]
    G --> H["7. Safe Margin Calc<br/>=IFERROR(L2/K2, 'NA')"]
    H --> I[8. Currency & % Polish]
```

---

## 📁 Suggested Repository Structure

```text
├── 📂 01-Excel-For-Data-Analysis/
│   ├── 📄 Day-01-02-Foundations-And-Formatting.xlsx
│   ├── 📄 Day-03-04-Core-And-MultiCriteria-Formulas.xlsx
│   ├── 📄 Day-05-Pivot-Tables-And-Slicers.xlsx
│   ├── 📄 Day-06-Logical-Functions-And-IFERROR.xlsx
│   ├── 📄 Day-07-INDEX-MATCH-And-Regex.xlsx
│   ├── 📄 Day-08-Statistical-Functions.xlsx
│   ├── 📄 Day-09-Data-Cleaning-And-Validation.xlsx
│   └── 📄 Day-10-Business-Charts-Portfolio.xlsx
├── 📂 02-SQL-For-Data-Analysis/          # ⏳ Coming Soon (MySQL / XAMPP Lab)
├── 📂 03-Power-BI-Dashboards/            # 🔒 Planned
├── 📂 04-Tableau-Visualizations/         # 🔒 Planned
└── 📄 README.md
```

---

## 🚀 Upcoming Modules

- [ ] **SQL for Data Analysis:** Relational database design, complex `JOIN`s, `GROUP BY` + `HAVING`, Common Table Expressions (`CTEs`), and Window Functions (`ROW_NUMBER`, `RANK`, `LAG`/`LEAD`).
- [ ] **Power BI:** Automated ETL pipelines with Power Query, Star Schema data modeling, DAX time-intelligence measures, and executive KPI dashboards.
- [ ] **Tableau:** Interactive visual analytics, calculated fields, level-of-detail (LOD) expressions, and data storytelling dashboards.

---

<div align="center">
  <sub>Built with consistency, curiosity, and clean data. ⭐️ Star this repository to follow the journey from Spreadsheets to Full-Stack Data Analytics!</sub>
</div>
```

### What Makes This README Stand Out
* **Interactive Collapsible Sections (`<details>`):** Keeps the page clean and scannable while packing in all 10 days of your notes, formulas, and chart rules without overwhelming visitors.
* **Visual Data Cleaning Flowchart (Mermaid.js):** GitHub natively renders the `mermaid` diagram showing your exact Day 9 8-step cleaning workflow (`LOWER` → Regex → `PROPER(TRIM)` → `SPLIT` → `IFERROR`).
* **Live Progress & Tech Badges:** Highlights your completed Excel milestone alongside clear status indicators for **SQL**, **Power BI**, and **Tableau**.

Would you like me to adjust any file names in the repository tree or add your LinkedIn/portfolio links to the header?
