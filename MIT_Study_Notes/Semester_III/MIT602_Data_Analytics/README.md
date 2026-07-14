# MIT602 - Data Analytics and Visualization

## Course Overview

| Detail | Information |
|--------|-------------|
| **Course Code** | MIT602 |
| **Credit Hours** | 3 |
| **Prerequisite** | MIT505/MIT559 (Database Management / Statistics) |
| **Course Type** | Core |
| **Evaluation** | Internal: 40% + External: 60% |

This course covers advanced data analytics techniques, visualization tools (Tableau, Power BI), data storytelling, and dashboard design. Students will learn to transform raw data into actionable insights through visual narratives.

---

## Unit 1: Foundations of Data Analytics

### 1.1 Data Analytics Lifecycle

```mermaid
graph LR
    A[Business Understanding] --> B[Data Acquisition]
    B --> C[Data Preparation]
    C --> D[Data Modeling]
    D --> E[Evaluation]
    E --> F[Deployment]
    F -.-> A
```

### 1.2 Types of Data Analytics

| Type | Description | Question Answered | Example |
|------|-------------|-------------------|---------|
| **Descriptive** | What happened? | Past events | Monthly sales reports |
| **Diagnostic** | Why did it happen? | Root causes | Sales decline analysis |
| **Predictive** | What will happen? | Future trends | Demand forecasting |
| **Prescriptive** | What should we do? | Recommendations | Inventory optimization |

### 1.3 Data Types and Structures

**Data Types:**
- **Structured:** Tables, spreadsheets, relational databases
- **Semi-structured:** JSON, XML, CSV
- **Unstructured:** Text, images, audio, video

**Data Measurement Scales:**

```mermaid
graph TD
    subgraph "Measurement Scales"
        A[Nominal - Categories]
        B[Ordinal - Ordered Categories]
        C[Interval - Equal Intervals]
        D[Ratio - True Zero Point]
    end
    A --> B --> C --> D
```

| Scale | Description | Examples | Operations |
|-------|-------------|----------|------------|
| **Nominal** | Named categories | Gender, color | Mode, frequency |
| **Ordinal** | Ordered categories | Rating (1-5), rank | Median, percentile |
| **Interval** | Equal intervals | Temperature, year | Mean, standard deviation |
| **Ratio** | True zero point | Height, weight, salary | All operations |

### 1.4 Data Quality Dimensions

| Dimension | Description | Metrics |
|-----------|-------------|---------|
| **Accuracy** | Correct values | Error rate |
| **Completeness** | Missing data | % of missing values |
| **Consistency** | No contradictions | Cross-table checks |
| **Timeliness** | Up-to-date | Data age |
| **Validity** | Follows rules | Schema compliance |
| **Uniqueness** | No duplicates | Duplicate count |

---

## Unit 2: Exploratory Data Analysis (EDA)

### 2.1 Descriptive Statistics

**Measures of Central Tendency:**
- **Mean (μ):** Average = Σx / n
- **Median:** Middle value when sorted
- **Mode:** Most frequent value

**Measures of Dispersion:**
- **Range:** Max - Min
- **Variance (σ²):** Σ(x-μ)² / n
- **Standard Deviation (σ):** √Variance
- **IQR:** Q3 - Q1
- **Coefficient of Variation:** (σ/μ) × 100%

**Skewness and Kurtosis:**

```mermaid
graph LR
    subgraph "Skewness"
        A[Negative - Left Tail] --> B[Zero - Symmetric] --> C[Positive - Right Tail]
    end
```

- **Skewness:** Measures asymmetry of distribution
  - Negative skew: Mean < Median < Mode
  - Zero: Mean = Median = Mode
  - Positive skew: Mode < Median < Mean
- **Kurtosis:** Measures tail thickness
  - Leptokurtic (K > 3): Heavy tails, sharp peak
  - Mesokurtic (K = 3): Normal distribution
  - Platykurtic (K < 3): Light tails, flat peak

### 2.2 Data Visualization for EDA

**Univariate Analysis:**
- Histogram (distribution)
- Box plot (outliers, quartiles)
- Density plot (smoothed distribution)

**Bivariate Analysis:**
- Scatter plot (two continuous)
- Bar chart (categorical vs continuous)
- Stacked bar (categorical vs categorical)

**Multivariate Analysis:**
- Scatter matrix (pairs plot)
- Heatmap (correlation matrix)
- Parallel coordinates

### 2.3 Correlation Analysis

**Pearson Correlation Coefficient:**

r = Σ((xi - x̄)(yi - ȳ)) / √(Σ(xi - x̄)² × Σ(yi - ȳ)²)

| r Value | Strength | Direction |
|---------|----------|-----------|
| ±1.0 | Perfect | Positive/Negative |
| ±0.7-0.9 | Strong | Positive/Negative |
| ±0.4-0.6 | Moderate | Positive/Negative |
| ±0.1-0.3 | Weak | Positive/Negative |
| 0 | None | No correlation |

**Important:** Correlation ≠ Causation. Spurious correlations can mislead.

### 2.4 Sampling Techniques

| Method | Description | Use Case |
|--------|-------------|----------|
| **Simple Random** | Equal probability | Homogeneous population |
| **Stratified** | Subgroups sampled proportionally | Heterogeneous population |
| **Cluster** | Groups randomly selected | Large geographic spread |
| **Systematic** | Every nth element | Ordered lists |
| **Convenience** | Easily available | Pilot studies |

---

## Unit 3: Statistical Analysis and Hypothesis Testing

### 3.1 Probability Distributions

**Discrete Distributions:**

| Distribution | Description | Parameters | Mean | Variance |
|-------------|-------------|------------|------|----------|
| **Binomial** | n trials, success/failure | n, p | np | np(1-p) |
| **Poisson** | Events in fixed interval | λ | λ | λ |
| **Uniform** | All outcomes equally likely | a, b | (a+b)/2 | (b-a)²/12 |

**Continuous Distributions:**

| Distribution | Description | Parameters | Mean | Variance |
|-------------|-------------|------------|------|----------|
| **Normal** | Bell curve | μ, σ | μ | σ² |
| **t-distribution** | Small samples, unknown σ | df | 0 | df/(df-2) |
| **Chi-square** | Sum of squared normals | k | k | 2k |
| **F-distribution** | Ratio of chi-squares | df1, df2 | df2/(df2-2) | Complex |

### 3.2 Central Limit Theorem

**Definition:** The sampling distribution of the sample mean approaches a normal distribution as sample size increases (n ≥ 30), regardless of population distribution.

**Importance:**
- Enables parametric tests with large samples
- Justifies use of z-tests and t-tests
- Foundation for confidence intervals

### 3.3 Hypothesis Testing Framework

**Steps:**
1. State H₀ and H₁
2. Choose significance level (α = 0.05)
3. Select test statistic
4. Compute p-value or critical value
5. Reject or fail to reject H₀
6. Draw conclusion

**Type I and Type II Errors:**

| Decision | H₀ True | H₀ False |
|----------|---------|----------|
| **Reject H₀** | Type I Error (α) | Correct (Power) |
| **Fail to Reject H₀** | Correct | Type II Error (β) |

**p-value Interpretation:**
- p < 0.01: Strong evidence against H₀
- p < 0.05: Moderate evidence against H₀
- p < 0.10: Weak evidence against H₀
- p ≥ 0.10: Insufficient evidence against H₀

### 3.4 Statistical Tests

**Z-Test (Known Variance):**

z = (x̄ - μ) / (σ / √n)

**T-Test (Unknown Variance):**

t = (x̄ - μ) / (s / √n)

**Types of T-Tests:**
- **One-sample:** Compare sample mean to known value
- **Independent two-sample:** Compare two independent groups
- **Paired:** Compare same group before/after

**Chi-Square Test:**

χ² = Σ (Oᵢ - Eᵢ)² / Eᵢ

**ANOVA (Analysis of Variance):**
- **One-way:** Compare means of 3+ groups
- **Two-way:** Effect of two factors
- **Repeated measures:** Same subjects, multiple conditions

---

## Unit 4: Advanced Analytics Techniques

### 4.1 Regression Analysis

**Simple Linear Regression:**

Y = β₀ + β₁X + ε

β₁ = Σ(xi - x̄)(yi - ȳ) / Σ(xi - x̄)²
β₀ = ȳ - β₁x̄

**Model Evaluation Metrics:**

| Metric | Formula | Interpretation |
|--------|---------|----------------|
| **R²** | 1 - SSres/SStot | % variance explained |
| **Adjusted R²** | 1 - (1-R²)(n-1)/(n-k-1) | Penalizes extra predictors |
| **RMSE** | √(Σ(yi-ŷi)²/n) | Average prediction error |
| **MAE** | Σ|yi-ŷi|/n | Average absolute error |
| **F-statistic** | MSreg/MSres | Overall model significance |

**Multiple Linear Regression:**

Y = β₀ + β₁X₁ + β₂X₂ + ... + βₖXₖ + ε

**Assumptions:**
1. Linearity
2. Independence of errors
3. Homoscedasticity (constant variance)
4. Normality of errors
5. No multicollinearity

### 4.2 Time Series Analysis

**Components:**
- **Trend (T):** Long-term direction
- **Seasonality (S):** Regular patterns
- **Cyclical (C):** Economic cycles
- **Irregular (I):** Random variation

**Decomposition:**

```mermaid
graph TD
    subgraph "Additive: Y = T + S + C + I"
        A[Y] --> B[T]
        A --> C[S]
        A --> D[C]
        A --> E[I]
    end
    subgraph "Multiplicative: Y = T × S × C × I"
        F[Y] --> G[T]
        F --> H[S]
        F --> I[C]
        F --> J[I]
    end
```

**Forecasting Methods:**

| Method | Description | Use Case |
|--------|-------------|----------|
| **Moving Average** | Average of last k periods | Smoothing |
| **Exponential Smoothing** | Weighted average, more weight to recent | Short-term |
| **ARIMA** | Auto-Regressive Integrated Moving Average | Complex patterns |
| **Holt-Winters** | Exponential with trend + seasonality | Seasonal data |

### 4.3 Classification and Clustering

**Classification Algorithms:**

| Algorithm | Description | Pros | Cons |
|-----------|-------------|------|------|
| **Logistic Regression** | Probability-based binary classification | Interpretable | Assumes linearity |
| **Decision Trees** | Tree-based rules | Visual, non-linear | Overfitting |
| **Random Forest** | Ensemble of trees | Robust, accurate | Computationally heavy |
| **SVM** | Max-margin hyperplane | Effective in high-D | Kernel selection |
| **Naive Bayes** | Bayes theorem with independence assumption | Fast, scalable | Independence assumption |

**Clustering Algorithms:**

| Algorithm | Type | Description | Number of Clusters |
|-----------|------|-------------|--------------------|
| **K-Means** | Partitioning | Minimizes within-cluster variance | Must specify K |
| **Hierarchical** | Agglomerative/Divisive | Builds dendrogram | Determined from dendrogram |
| **DBSCAN** | Density-based | Clusters by density | Automatic |
| **Gaussian Mixture** | Probabilistic | Soft assignment | Must specify K |

**Elbow Method for K-Means:**
```python
# Within-Cluster Sum of Squares (WCSS)
for k in range(1, 10):
    kmeans = KMeans(n_clusters=k)
    kmeans.fit(data)
    wcss.append(kmeans.inertia_)
# Plot WCSS vs k - elbow point = optimal k
```

### 4.4 Dimensionality Reduction

**PCA (Principal Component Analysis):**
1. Standardize data
2. Compute covariance matrix
3. Compute eigenvalues and eigenvectors
4. Sort eigenvectors by eigenvalues
5. Select top k principal components

**t-SNE:** Non-linear dimensionality reduction for visualization
**UMAP:** Fast non-linear reduction, better preservation of structure

---

## Unit 5: Data Visualization Theory and Principles

### 5.1 Visual Perception and Cognition

**Pre-attentive Processing:** Visual properties perceived in <200ms

```mermaid
graph TD
    subgraph "Pre-attentive Attributes"
        A[Color] --> B[Hue]
        A --> C[Intensity]
        D[Form] --> E[Orientation]
        D --> F[Shape]
        D --> G[Size]
        H[Movement] --> I[Flicker]
        H --> J[Motion]
        K[Spatial] --> L[Position]
    end
```

**Gestalt Principles:**
- **Proximity:** Objects close together are perceived as groups
- **Similarity:** Similar objects are perceived as related
- **Continuity:** Smooth patterns are preferred
- **Closure:** Mind completes incomplete shapes
- **Figure-Ground:** Separating foreground from background

### 5.2 Chart Types and Best Practices

**Chart Selection Guide:**

| Data Relationship | Chart Type | Example |
|-------------------|------------|---------|
| **Comparison** | Bar chart, Column chart | Sales by region |
| **Composition** | Pie chart, Stacked bar | Market share |
| **Distribution** | Histogram, Box plot | Age distribution |
| **Trend** | Line chart, Area chart | Revenue over time |
| **Correlation** | Scatter plot | Price vs demand |
| **Hierarchy** | Treemap, Sunburst | Organization structure |
| **Flow** | Sankey diagram | Website traffic flow |
| **Geospatial** | Map, Choropleth | Regional sales |

**Best Practices:**
1. Choose the right chart type
2. Minimize chart junk (Tufte principle)
3. Use consistent color schemes
4. Label axes clearly
5. Consider color-blind viewers
6. Sort data meaningfully
7. Use appropriate scales (start at 0 for bar charts)
8. Limit legend items (5-7 max)

### 5.3 Color Theory for Visualization

**Color Schemes:**

| Type | Description | Use Case |
|------|-------------|----------|
| **Sequential** | Single hue, varying intensity | Ordered data (low to high) |
| **Diverging** | Two hues, neutral center | Data with critical midpoint |
| **Qualitative** | Distinct hues | Categorical data |
| **Highlighting** | One distinct color, rest muted | Emphasize key data |

**Color Accessibility:**
- Avoid red-green combinations
- Use patterns/texture as backup
- Maintain sufficient contrast
- Test with simulation tools

### 5.4 Data Storytelling Framework

**The Narrative Arc:**

```mermaid
graph LR
    A[Setup] --> B[Conflict] --> C[Rising Action] --> D[Climax] --> E[Resolution] --> F[Call to Action]
```

**Elements of Data Storytelling:**
- **Data:** The factual foundation
- **Narrative:** The story structure
- **Visuals:** Supporting evidence
- **Context:** Background information
- **Insights:** Key takeaways
- **Action:** What to do with insights

**Storyboarding Process:**
1. Define audience and goal
2. Identify key insights
3. Structure the narrative
4. Design visuals for each point
5. Add context and annotations
6. Review and refine

---

## Unit 6: Tableau for Data Visualization

### 6.1 Tableau Architecture

```mermaid
graph TD
    subgraph "Tableau Architecture"
        A[Data Source] --> B[Data Engine - TDE/Hyper]
        B --> C[VizQL - Query Translation]
        C --> D[Render Engine]
        D --> E[Dashboard/Story]
    end
```

**Tableau Products:**
- **Tableau Desktop:** Authoring environment
- **Tableau Server:** Enterprise sharing
- **Tableau Online:** Cloud-based
- **Tableau Public:** Free, public sharing
- **Tableau Prep:** Data preparation

### 6.2 Tableau Interface and Concepts

**Core Concepts:**
- **Dimensions:** Categorical fields (blue pills)
- **Measures:** Numerical fields (green pills)
- **Discrete:** Blue, separate categories
- **Continuous:** Green, connected range

**Shelves and Cards:**
- **Columns Shelf:** X-axis fields
- **Rows Shelf:** Y-axis fields
- **Marks Card:** Color, size, label, detail, tooltip
- **Filters Shelf:** Data filtering
- **Pages Shelf:** Page-based animation

### 6.3 Visualization Types in Tableau

| Chart Type | How to Create | Use Case |
|------------|---------------|----------|
| **Bar Chart** | Dimension on Columns, Measure on Rows | Category comparison |
| **Line Chart** | Date on Columns, Measure on Rows | Time trends |
| **Scatter Plot** | Measure on both Columns and Rows | Correlation |
| **Heat Map** | Dimension on Rows/Columns, Measure on Color | Matrix patterns |
| **Tree Map** | Dimension on Detail, Measure on Size | Hierarchical composition |
| **Box Plot** | Dimension on Columns, Measure on Rows | Distribution analysis |
| **Dual Axis** | Two measures, synchronize axes | Combined metrics |

### 6.4 Calculated Fields and Table Calculations

**Calculated Field Types:**
- **Row-level:** Per-row calculation
- **Aggregate:** SUM, AVG, COUNT, MIN, MAX
- **Table Calculation:** Running total, percent of total

**Common Calculated Fields:**
```sql
-- Example calculated field syntax
IF SUM([Sales]) > 100000 THEN "High"
ELSEIF SUM([Sales]) > 50000 THEN "Medium"
ELSE "Low"
END

-- Running total
RUNNING_SUM(SUM([Profit]))

-- Year-over-Year growth
(SUM([Sales]) - LOOKUP(SUM([Sales]), -1)) / ABS(LOOKUP(SUM([Sales]), -1))
```

### 6.5 Dashboard Design

**Dashboard Types:**

| Type | Purpose | Update Frequency |
|------|---------|------------------|
| **Strategic** | High-level KPIs | Daily/Weekly |
| **Operational** | Real-time monitoring | Real-time |
| **Analytical** | Deep analysis | Ad-hoc |

**Dashboard Design Principles:**
1. **Define purpose:** One goal per dashboard
2. **Use F-pattern:** Place key metrics top-left
3. **Consistent layout:** Grid-based alignment
4. **Minimal clutter:** Only essential elements
5. **Interactivity:** Filters, parameters, actions
6. **Mobile optimization:** Responsive design

**Tableau Dashboard Actions:**
- **Filter Actions:** Click to filter other sheets
- **Highlight Actions:** Click to highlight related data
- **URL Actions:** Click to open web page
- **Parameter Actions:** Click to change parameter values

---

## Unit 7: Power BI

### 7.1 Power BI Components

```mermaid
graph TD
    subgraph "Power BI Ecosystem"
        A[Power BI Desktop] --> B[Power BI Service]
        B --> C[Power BI Mobile]
        A --> D[Power BI Report Builder]
        E[Power BI Gateway] --> B
    end
```

### 7.2 Power Query and Data Transformation

**Power Query (M Language) Operations:**

| Operation | M Function | Description |
|-----------|------------|-------------|
| **Change Type** | Table.TransformColumnTypes | Set data types |
| **Remove Columns** | Table.RemoveColumns | Drop unnecessary columns |
| **Filter Rows** | Table.SelectRows | Row-level filtering |
| **Merge Queries** | Table.NestedJoin | SQL-style JOIN |
| **Append Queries** | Table.Combine | UNION all |
| **Group By** | Table.Group | Aggregation |
| **Pivot/Unpivot** | Table.Pivot/Unpivot | Column-row transformation |
| **Split Column** | Table.SplitColumn | Delimiter-based split |
| **Replace Values** | Table.ReplaceValue | Find and replace |

**M Code Example:**
```powerquery
let
    Source = Excel.Workbook(File.Contents("C:\data.xlsx"), null, true),
    Sales_Table = Source{[Item="Sales",Kind="Table"]}[Data],
    #"Changed Type" = Table.TransformColumnTypes(Sales_Table,{
        {"Date", type date}, {"Amount", type number}
    }),
    #"Filtered Rows" = Table.SelectRows(#"Changed Type", 
        each [Amount] > 1000)
in
    #"Filtered Rows"
```

### 7.3 DAX (Data Analysis Expressions)

**DAX Functions Categories:**

| Category | Key Functions | Description |
|----------|--------------|-------------|
| **Aggregation** | SUM, AVERAGE, COUNT, MIN, MAX | Basic aggregations |
| **Logical** | IF, AND, OR, NOT, SWITCH | Conditional logic |
| **Filter** | CALCULATE, FILTER, ALL, ALLEXCEPT | Context modification |
| **Time Intelligence** | TOTALYTD, SAMEPERIODLASTYEAR, DATEADD | Time-based calculations |
| **Relationship** | RELATED, RELATEDTABLE | Cross-table navigation |

**Key DAX Formulas:**

```dax
-- YTD Sales
YTD Sales = TOTALYTD(SUM(Sales[Amount]), 'Date'[Date])

-- Previous Year Sales
PY Sales = CALCULATE(SUM(Sales[Amount]), SAMEPERIODLASTYEAR('Date'[Date]))

-- YoY Growth %
YoY Growth = DIVIDE([YTD Sales] - [PY Sales], [PY Sales], 0)

-- Dynamic Ranking
Rank = RANKX(ALL(Products[Name]), SUM(Sales[Amount]), , DESC, Dense)
```

### 7.4 Power BI DAX Table Relationships

**Relationship Types:**
- **One-to-Many (1:*):** Most common
- **Many-to-One (*:1):** Reverse of above
- **One-to-One (1:1):** Rare
- **Many-to-Many (*:*):** Bridge table approach

**Star Schema:**

```mermaid
graph TD
    subgraph "Fact Table"
        F[Sales Fact]
    end
    subgraph "Dimension Tables"
        D1[Date]
        D2[Product]
        D3[Customer]
        D4[Store]
    end
    D1 --> F
    D2 --> F
    D3 --> F
    D4 --> F
```

### 7.5 Power BI Report Design

**Report Page Layout:**
1. **Title/Header:** Report name, logo, date
2. **Key KPIs:** Top metrics (cards, gauges)
3. **Main Visualization:** Primary chart
4. **Secondary Visuals:** Supporting analysis
5. **Filters:** Slicers, filter pane
6. **Bookmarks:** Page navigation

**Power BI Best Practices:**
- Use consistent theme
- Limit visuals per page (3-7)
- Enable drill-through for detail
- Use bookmarks for storytelling
- Implement row-level security (RLS) for data access control
- Optimize data model (star schema)

---

## Unit 8: Big Data Visualization and Emerging Trends

### 8.1 Big Data Visualization Challenges

| Challenge | Description | Solution |
|-----------|-------------|----------|
| **Volume** | Too much data to render | Aggregation, sampling |
| **Velocity** | Real-time data streaming | Stream processing |
| **Variety** | Multiple data formats | Data lake, schema-on-read |
| **Veracity** | Data quality issues | Data cleaning, validation |
| **Visual Clutter** | Overlapping data points | Transparency, clustering |

### 8.2 Real-time Data Visualization

**Architecture:**

```mermaid
graph LR
    A[Data Source] --> B[Stream Processor]
    B --> C[Real-time Analytics]
    C --> D[Visualization Engine]
    D --> E[Dashboard]
```

**Tools:**
- Apache Kafka + Kibana
- Apache Storm + Grafana
- Spark Streaming + Databricks
- Power BI Real-time datasets

### 8.3 AI-Powered Analytics

**Augmented Analytics:**
- **Natural Language Query (NLQ):** Ask questions in plain English
- **Natural Language Generation (NLG):** Auto-generated insights
- **Automated ML:** AutoML for pattern detection
- **Anomaly Detection:** AI identifies outliers

**Tableau Ask Data:** NLQ interface
**Power BI Q&A:** Natural language queries
**ThoughtSpot:** AI-driven search analytics

### 8.4 Emerging Trends

| Trend | Description | Tools |
|-------|-------------|-------|
| **Embedded Analytics** | Visualizations within apps | Tableau Embedded, Power BI Embedded |
| **Augmented Reality** | Data overlay in AR | Microsoft HoloLens, ARKit |
| **Data Storytelling** | Narrative-driven visualizations | Flourish, Datawrapper |
| **Collaborative Analytics** | Team-based analysis | Google Data Studio, Tableau Online |
| **Edge Analytics** | Processing at data source | IoT edge devices |

---

## Important TU Exam Questions with Answers

### Short Answer Questions (2-3 marks)

**Q1: Differentiate between descriptive, predictive, and prescriptive analytics.**

**A:** Descriptive analytics answers "What happened?" using historical data. Predictive analytics answers "What will happen?" using statistical models and ML. Prescriptive analytics answers "What should we do?" using optimization and simulation.

**Q2: What is the difference between a dimension and a measure in Tableau?**

**A:** Dimensions are categorical fields (blue pills) used for grouping and labeling. Measures are numerical fields (green pills) used for aggregation (SUM, AVG, COUNT). Dimensions create headers; measures create axes.

**Q3: Define R² and its significance.**

**A:** R² (coefficient of determination) measures the proportion of variance in the dependent variable explained by independent variables. Range: 0 to 1. Higher R² indicates better model fit. R² = 0.85 means 85% of variance is explained by the model.

**Q4: What is the Central Limit Theorem?**

**A:** CLT states that the sampling distribution of sample means approaches a normal distribution as sample size increases (n ≥ 30), regardless of the population distribution shape.

**Q5: Explain Gestalt principles in visualization.**

**A:** Gestalt principles describe how humans perceive visual elements as organized patterns: Proximity (near objects grouped), Similarity (similar objects grouped), Closure (mind completes shapes), and Continuity (preference for smooth lines).

**Q6: What is the difference between Power Query and DAX in Power BI?**

**A:** Power Query (M language) is used for ETL/data transformation (cleaning, merging, shaping data). DAX is used for data modeling (calculated columns, measures, time intelligence). Power Query operates before data load; DAX operates in the data model.

**Q7: List the four types of data measurement scales.**

**A:** 1) Nominal (categories, no order), 2) Ordinal (ordered categories), 3) Interval (equal intervals, no true zero), 4) Ratio (true zero point, all operations).

**Q8: What is the purpose of a star schema?**

**A:** Star schema is a data modeling approach with a central fact table (measures) connected to surrounding dimension tables (attributes). It optimizes query performance, simplifies understanding, and is the foundation for OLAP systems.

### Long Answer Questions (8-10 marks)

**Q9: Explain the complete data analytics lifecycle and its phases.**

**A:** The data analytics lifecycle consists of six phases:

1. **Business Understanding:** Define objectives, requirements, scope
2. **Data Acquisition:** Identify and collect data from various sources
3. **Data Preparation:** Clean, transform, integrate, and standardize data
4. **Data Modeling:** Apply statistical or ML models to extract insights
5. **Evaluation:** Assess model performance, validate results
6. **Deployment:** Implement solution, monitor, maintain

Each phase connects iteratively, as insights may lead back to business understanding or additional data collection.

**Q10: Explain hypothesis testing with an example. Describe Type I and Type II errors.**

**A:** Hypothesis testing is a statistical method to make decisions using sample data.

**Example:** Test if a new drug is effective.

1. H₀: Drug has no effect (μ = 0)
2. H₁: Drug has effect (μ ≠ 0)
3. α = 0.05
4. Compute test statistic (t or z)
5. If p < 0.05, reject H₀

**Errors:**
- **Type I (α):** False positive - rejecting true H₀. Concluding drug works when it doesn't.
- **Type II (β):** False negative - failing to reject false H₀. Concluding drug doesn't work when it does.

Lower α reduces Type I but increases Type II. Power = 1 - β.

**Q11: Compare and contrast Tableau and Power BI as visualization tools.**

**A:**

| Feature | Tableau | Power BI |
|---------|---------|----------|
| **Learning Curve** | Steeper | Moderate |
| **Data Connectivity** | Extensive connectors | Microsoft-centric |
| **Visualizations** | Rich, flexible | Good, extending |
| **Pricing** | Expensive | Affordable (Pro) |
| **Integration** | Independent | Microsoft ecosystem |
| **DAX/M Language** | Tableau functions | DAX + M Language |
| **Mobile** | Good | Excellent |
| **AI Features** | Ask Data, Explain Data | Q&A, Quick Insights |
| **Community** | Large, active | Growing, Microsoft-backed |
| **Performance** | Fast (Hyper engine) | Good (VertiPaq) |
| **Sharing** | Server/Online | Service/Apps |

**When to use Tableau:** Complex visualizations, enterprise analytics, ad-hoc analysis
**When to use Power BI:** Microsoft shop, budget-conscious, integrated reporting

**Q12: Explain the process of building a dashboard in Tableau.**

**A:** Tableau Dashboard Development Process:

1. **Connect to Data:** File, database, cloud, web
2. **Explore Data:** Understand structure, dimensions, measures
3. **Create Worksheets:** Build individual visualizations
   - Add fields to Rows/Columns
   - Configure Marks (color, size, label)
   - Apply filters
4. **Build Dashboard:**
   - Drag worksheets onto dashboard canvas
   - Arrange in grid layout
   - Add dashboard elements (text, images, web pages)
5. **Add Interactivity:**
   - Filter actions (click to filter)
   - Highlight actions
   - URL actions
   - Parameters for input control
6. **Format and Refine:**
   - Consistent color scheme
   - Title and annotations
   - Device layout for mobile
7. **Publish and Share:**
   - Publish to Tableau Server/Online
   - Set permissions
   - Schedule refresh

**Q13: What is correlation analysis? Explain Pearson correlation coefficient and its interpretation.**

**A:** Correlation analysis measures the strength and direction of linear relationship between two continuous variables.

**Pearson Correlation Coefficient (r):**
r = Σ((xi - x̄)(yi - ȳ)) / √(Σ(xi - x̄)² × Σ(yi - ȳ)²)

Range: -1 ≤ r ≤ 1

**Interpretation:**
- r = +1: Perfect positive correlation
- r = -1: Perfect negative correlation
- r = 0: No linear correlation
- r > 0.7: Strong positive
- r < -0.7: Strong negative
- 0.3 < r < 0.7: Moderate
- r < 0.3: Weak

**Important Caveats:**
- Correlation ≠ Causation
- Sensitive to outliers
- Only measures linear relationships
- Use scatter plot for visual check

**Q14: Explain DAX time intelligence functions with examples.**

**A:** DAX time intelligence functions enable calculations across time periods.

**Prerequisite:** Requires a date table marked as date table with continuous dates.

**Common Functions:**

1. **TOTALYTD:** Year-to-date total
```dax
YTD Sales = TOTALYTD(SUM(Sales[Amount]), 'Date'[Date])
```

2. **SAMEPERIODLASTYEAR:** Previous year comparison
```dax
PY Sales = CALCULATE(SUM(Sales[Amount]), SAMEPERIODLASTYEAR('Date'[Date]))
```

3. **DATEADD:** Shift periods
```dax
Sales Last Month = CALCULATE(SUM(Sales[Amount]), DATEADD('Date'[Date], -1, MONTH))
```

4. **DATESBETWEEN:** Custom period
```dax
Sales Q1 = CALCULATE(SUM(Sales[Amount]), DATESBETWEEN('Date'[Date], "2024-01-01", "2024-03-31"))
```

5. **PARALLELPERIOD:** Full period shift
```dax
Sales Previous Qtr = CALCULATE(SUM(Sales[Amount]), PARALLELPERIOD('Date'[Date], -1, QUARTER))
```

### Numerical Problems

**Q15: Calculate Pearson correlation coefficient.**

**Problem:** Given X = [10, 12, 8, 15, 20] and Y = [25, 30, 22, 35, 40], calculate r.

**Solution:**
```
x̄ = (10+12+8+15+20)/5 = 65/5 = 13
ȳ = (25+30+22+35+40)/5 = 152/5 = 30.4

xi  yi  (xi-x̄)  (yi-ȳ)  (xi-x̄)²  (yi-ȳ)²  (xi-x̄)(yi-ȳ)
10  25   -3      -5.4     9         29.16     16.2
12  30   -1      -0.4     1          0.16      0.4
8   22   -5      -8.4    25         70.56     42.0
15  35    2       4.6     4         21.16      9.2
20  40    7       9.6    49         92.16     67.2

Σ(xi-x̄)² = 9+1+25+4+49 = 88
Σ(yi-ȳ)² = 29.16+0.16+70.56+21.16+92.16 = 213.2
Σ(xi-x̄)(yi-ȳ) = 16.2+0.4+42.0+9.2+67.2 = 135.0

r = 135.0 / √(88 × 213.2)
r = 135.0 / √18761.6
r = 135.0 / 136.97
r = 0.986
```

**Interpretation:** Very strong positive correlation (r = 0.986)

---

## References

1. Few, S. (2012). *Show Me the Numbers: Designing Tables and Graphs to Enlighten.* Analytics Press.
2. Tufte, E. (2001). *The Visual Display of Quantitative Information.* Graphics Press.
3. Knaflic, C.N. (2015). *Storytelling with Data.* Wiley.
4. Nussbaumer Knaflic, C. (2015). *Storytelling with Data: A Data Visualization Guide.* Wiley.
5. Tableau Software. (2024). *Tableau Desktop Certified Associate Exam Guide.*
6. Microsoft. (2024). *Power BI Documentation and Learning Paths.*
7. Field, A. (2018). *Discovering Statistics Using IBM SPSS Statistics.* Sage.
8. James, G., et al. (2021). *An Introduction to Statistical Learning.* Springer.
9. Kirk, A. (2016). *Data Visualisation: A Handbook for Data Driven Design.* Sage.
10. Provost, F. & Fawcett, T. (2013). *Data Science for Business.* O'Reilly.
