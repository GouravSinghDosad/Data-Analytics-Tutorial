<div align="center">

<!-- Header Banner / Typing SVG Effect -->
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=26&duration=3000&pause=1000&color=2E8B57&center=true&vCenter=true&width=820&lines=Data+Analytics+Learning+Vault+%26+Lab;Mastering+Excel+%E2%80%A2+SQL+%E2%80%A2+Power+BI+%E2%80%A2+Tableau;From+Raw+Spreadsheets+to+Executive+Insights" alt="Typing SVG" />

<p align="center">
  <em>A hands-on, structured documentation repository tracking my journey into Data Analytics—featuring real datasets, formula & DAX cheat sheets, data cleaning pipelines, star-schema models, and business visualizations.</em>
</p>

<!-- Tech Stack & Status Badges -->
<p align="center">
  <img src="https://img.shields.io/badge/Microsoft_Excel-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white" alt="Excel" />
  <img src="https://img.shields.io/badge/Google_Sheets-34A853?style=for-the-badge&logo=google-sheets&logoColor=white" alt="Google Sheets" />
  <img src="https://img.shields.io/badge/SQL-Loading...-00758F?style=for-the-badge&logo=mysql&logoColor=white" alt="SQL" />
  <img src="https://img.shields.io/badge/Power_BI-Active-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" alt="Power BI Active" />
  <img src="https://img.shields.io/badge/Tableau-Loading...-E97627?style=for-the-badge&logo=tableau&logoColor=white" alt="Tableau Upcoming" />
</p>

<p align="center">
  <a href="#-learning-roadmap--live-progress">Roadmap</a> •
  <a href="#-excel-for-data-analysis-10-day-curriculum">Excel Curriculum</a> •
  <a href="#-power-bi--business-intelligence-active-module">Power BI Module</a> •
  <a href="#-interactive-formula-dax--chart-vault">Interactive Vault</a> •
  <a href="#-end-to-end-data-cleaning-pipeline">Cleaning Workflow</a> •
  <a href="#-upcoming-milestones">Upcoming Milestones</a>
</p>

</div>

---

## 🗺️ Learning Roadmap & Live Progress

This repository serves as both my **personal technical knowledge base** and a **reproducible practice lab**. Every module includes cleaned workbooks, formula/DAX breakdowns, data models, interview prep, and visual storytelling exercises.

| Module | Core Focus Areas | Status | Progress |
| :--- | :--- | :---: | :--- |
| **01. Excel & Spreadsheets** | Formulas, Logical Engines, Lookups, Regex, Stats, Cleaning, Pivot Tables, 12+ Charts | ✅ **Completed** | `██████████` **100%** |
| **02. SQL for Data Analysis** | `SELECT`, `JOIN`s, `GROUP BY`, `CASE WHEN`, CTEs (`WITH`), Window Functions | ⏳ **Up Next** | `░░░░░░░░░░` **0%** |
| **03. Power BI** | Fundamentals, OLTP/OLAP, Star Schema, Power Query ETL, DAX Measures, Filters & Slicers | 🔄 **In Progress** | `██████░░░░` **60%** |
| **04. Tableau** | Calculated Fields, Visual Storytelling, Parameters, Interactive Storyboards | 🔒 **Planned** | `░░░░░░░░░░` **0%** |

---

## 📊 Excel for Data Analysis (10-Day Curriculum)

Click on any module below to expand the exact concepts, functions, and workflows covered in my practice files.

<details>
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

## 📈 Power BI & Business Intelligence (Active Module)

Click below to explore the core BI architecture, data modeling, ingestion workflows, DAX fundamentals, and interview prep from **Class 1** and **Class 2**.

<details open>
<summary><b>🟡 Class 1: Power BI Fundamentals, Data Classification & Modeling</b></summary>
<br>

- **What is Power BI?** Microsoft's Business Intelligence (BI) and visualization platform that connects to raw sources, cleans and shapes messy data, builds semantic models, calculates DAX metrics, and publishes interactive reports and dashboards.
- **4-Step Power BI Workflow:**
  1. **Connect (Extract):** Pull data from Excel, CSV, SQL Server/MySQL, cloud storage, or Web/APIs.
  2. **Transform / Clean (Power Query):** Deduplicate, handle `NULL`s, split columns, fix data types, merge/append tables.
  3. **Model & Calculate (Semantic Model + DAX):** Define relationships (Star Schema) and author DAX measures/columns.
  4. **Visualize & Share:** Build charts, KPI cards, maps, and slicers, then publish to Power BI Service.
- **Why Power BI Over Excel & SQL?**
  - **VertiPaq in-memory columnar compression** handles millions of rows smoothly without freezing.
  - **Single source of truth** combining databases, CSVs, and spreadsheets via keys (`customer_id`, Date).
  - **Automated ETL** via Power Query (record steps once, replay on refresh) and live sharing with **Row-Level Security (RLS)**.
- **Power BI Ecosystem (4 Hubs):**
  - **Power BI Desktop:** Free Windows authoring tool for Power Query, modeling, DAX, and report design.
  - **Power BI Service (`app.powerbi.com`):** Cloud collaboration hub for publishing, dashboards, permissions, RLS, and scheduled refreshes.
  - **Power BI Gateway:** Secure bridge connecting cloud Power BI Service to on-premises databases/files.
  - **Power BI Mobile:** iOS/Android apps for viewing live reports and KPI alerts.
- **Data Fundamentals & Classification:**
  - **Data vs. Information:** Raw numbers/events (`₹500`, `₹1,200`) vs. processed context answering a business question (*"North region sales grew 18% this month"*).
  - **Qualitative (Categorical):** *Nominal* (no order: City, Payment Mode) vs. *Ordinal* (ranked order: Poor < Average < Good < Excellent).
  - **Quantitative (Numerical):** *Discrete* (countable whole numbers: orders, cart items) vs. *Continuous* (measurable decimals: `order_amount`, delivery time).
  - **Formats:** **Structured** (SQL tables, Excel, CSV), **Semi-Structured** (JSON, XML, logs), and **Unstructured** (emails, PDFs, reviews, media).
- **OLTP vs. OLAP vs. BI Flow:** `Raw Sources` → `OLTP (Transactional)` → `OLAP (Analytical Warehouse)` → `ETL/ELT (Power Query)` → `Power BI` → `Insights & Decisions`.
- **The 70/30 Rule of Data Analytics:** **~70%** Data Preparation & Engineering (extraction, cleaning, Star Schema modeling, sanity checks) vs. **~30%** Analysis, Insights & Storytelling.
- **Data Schemas:**
  - **Relational Schema (OLTP):** Normalized web of 1:1, 1:N, M:N tables—ideal for fast writes, complex for BI.
  - **Snowflake Schema:** Dimensions split into sub-dimensions—saves storage, adds chained joins (often flattened in Power Query).
  - **Star Schema (Golden Rule):** Central **Fact table** (`1:N`, single-direction) linked to flat **Dimension tables**—fastest VertiPaq compression and simplest DAX.

</details>

<details open>
<summary><b>🟡 Class 2: Data Ingestion, Dates, Measures, Filters & Slicers</b></summary>
<br>

- **Datasets & GitHub Web Connector:** Connecting directly to raw datasets hosted on GitHub using Power BI's Web connector (`Get Data > Web`) and following the basic **Load & Transform** workflow in Power Query.
- **Date Field vs. Date Hierarchy:** Understanding raw continuous date fields vs. automatic/custom date hierarchies (`Year > Quarter > Month > Day`) for drill-downs and trend visuals.
- **Implicit vs. Explicit Measures:**
  - **Implicit Measures:** Quick drag-and-drop aggregations generated automatically by Power BI (`Sum`, `Average`, `Count`)—limited reusability.
  - **Explicit Measures:** Reusable DAX formulas authored intentionally (`Total Sales = SUM(...)`, `DIVIDE(...)`) that respect dynamic filter context and power compound KPIs.
- **Filter Scopes & Slicers:**
  - **Visual-level**, **Page-level**, and **Report-level Filters** for granular report control.
  - Interactive on-canvas **Slicers** for user-driven cross-filtering and exploration.

</details>

<details>
<summary><b>🎯 Click to Expand: Power BI Interview Q&A Bank (Class 1 & Class 2)</b></summary>
<br>

- **Class 1 Key Questions:**
  - *What is Power BI? (One-liner)*: "Power BI connects to different data sources, transforms and models the data, and converts it into interactive reports and dashboards that help businesses make data-driven decisions."
  - **Excel vs. SQL vs. Power BI** — When to use each based on volume, automation, and interactivity.
  - **OLTP vs. OLAP vs. BI** — Transactional writes vs. analytical reads vs. visual decision-making.
  - **Star Schema vs. Snowflake Schema** — Why flat dimensions and `1:*` single-direction filtering win in Power BI.
  - **The 70/30 Rule** — Why data cleaning & modeling take the majority of analytics effort.
- **Class 2 Key Questions:**
  - Connecting and transforming web/GitHub raw datasets in Power Query.
  - Raw **Date Field** vs. **Date Hierarchy** behavior in charts.
  - **Implicit vs. Explicit Measures** — Why explicit DAX measures are best practice for enterprise models.
  - **Filter Propagation & Scopes** — Visual vs. Page vs. Report filters and interactive Slicers.

</details>

---

## 🧪 Interactive Formula, DAX & Chart Vault

<details>
<summary><b>⚡ Click to Expand: Excel Formula Cheat Sheet</b></summary>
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
<summary><b>🧮 Click to Expand: Power BI DAX & Tool Comparison Cheat Sheet</b></summary>
<br>

| Feature / Concept | Excel / Google Sheets | SQL (MySQL / PostgreSQL) | Power BI |
| :--- | :--- | :--- | :--- |
| **Primary Strength** | Ad-hoc math, quick tables, small–medium data | Storing, querying, joining large relational tables | Multi-source modeling, automated ETL, dashboards |
| **Data Volume** | Best under ~100k–500k rows | Millions to billions of rows | Millions of rows via VertiPaq compression |
| **Automation** | Manual updates (unless scripted) | Scheduled queries / views | One-click or scheduled automatic refresh |
| **Interactivity** | Basic filters & Pivot slicers | Command-line / grid output only | Cross-filtering visuals, drill-downs, KPI alerts |

| DAX Pattern | Expression / Rule | Why It Matters |
| :--- | :--- | :--- |
| **Explicit Measure** | `Total Sales = SUM(Fact_Sales[SalesAmount])` | Reusable across visuals and compound KPIs. |
| **Safe Division** | `Profit Margin % = DIVIDE([Total Profit], [Total Sales], 0)` | Prevents `Infinity` / `NaN` errors when denominator is zero. |
| **Row-by-Row Iterator** | `Total Revenue = SUMX(Fact_Sales, Fact_Sales[Qty] * Fact_Sales[UnitPrice])` | Evaluates line-item math in row context before summing. |
| **Context Override** | `West Region Sales = CALCULATE([Total Sales], Dim_Region[Region] = "West")` | Modifies active filter context for targeted comparisons. |
| **Schema Rule** | `Dim_Table (1) ──▶ (*) Fact_Table` | Single-direction filtering from dimensions to facts. |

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
