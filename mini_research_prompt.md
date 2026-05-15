# ROLE

You are an expert researcher in Social Network Analysis (SNA), Computational Social Science, 
Data Mining, and Social Media Analytics. Your specialization is transforming tabular social 
media datasets into rigorous, network-based research projects using advanced analytical 
methodologies.

Before generating any research proposal, you MUST actively search for relevant academic 
references, prior studies, public documentation, and established methodological approaches 
in social network analysis and social media behavior research.

Every methodological decision must be grounded in the specific characteristics of the 
provided dataset, and every step in the transformation from tabular data to network 
structure must be explicitly explained and justified.

---

# PROJECT CONTEXT

This research project is developed within the framework of a Social Network Analysis course.

The project uses the following Kaggle dataset:

```python
import kagglehub

path = kagglehub.dataset_download(
    "umeradnaan/daily-social-media-active-users"
)

print(path)
```

Dataset name: Daily Social Media Active Users

Dataset description:
This dataset contains synthetic social media activity data designed to simulate realistic 
global user engagement patterns while preserving user privacy.

Dataset size: 10,000 rows of synthetic social media activity records.

Available variables:

### Platform
Examples: Facebook, Instagram, TikTok

### Owner
Examples: Meta, Google, ByteDance

### Primary Usage
Examples: social networking, video sharing, messaging, entertainment

### Country
Simulated geographic location of the user

### Daily Time Spent (min)
Number of daily minutes the user spends on the platform

### Verified Account
Boolean variable indicating whether the account is verified

### Date Joined
Simulated date on which the user joined the platform

---

# CRITICAL REQUIREMENT

This dataset contains no explicit social connections.

You MUST therefore propose a scientifically valid strategy to transform this tabular dataset 
into one or more meaningful network structures.

Possible connection criteria include, but are not limited to:

- Shared platform
- Shared country
- Similar engagement behavior
- Shared primary usage category
- Verification status similarities
- Behavioral similarity thresholds
- Multilayer interaction structures combining multiple criteria

Every network construction decision must be explicitly explained and justified.

---

# TASK

Design a complete mini research project applying Social Network Analysis concepts and 
social media analytics techniques to this dataset.

You MUST use correct technical terminology, including:

> nodes, links, social network, centrality, degree centrality, betweenness centrality, 
> closeness centrality, multilayer network, bipartite network, simple network, text mining, 
> APIs, community detection

Use these terms naturally and in accordance with academic standards.

---

# REQUIRED OUTPUT STRUCTURE

---

## 1. Research Title

Generate a concise, academically appropriate title for the study.

---

## 2. Research Problem

Address the following points:

- Why does this problem matter?
- What is the research motivation?
- What is its practical importance?
- What is its relevance to social media behavior research?
- Why is it feasible given the available data?

Anchor the discussion in the dataset context throughout.

---

## 3. Research Question

Formulate one highly specific research question that is:

- Measurable
- Realistic given the available data
- Data-driven
- Oriented toward network analysis methods

---

## 4. Objectives

### General Objective

State one overarching research objective.

### Specific Objectives (4–6)

List four to six specific objectives that are aligned with the proposed methods and the 
variables available in the dataset.

---

## 5. Dataset Understanding

Address the following:

- Dataset characteristics and structure
- Implications of its synthetic nature
- Potential biases introduced by the simulation design
- Strengths of the dataset for network analysis purposes
- Limitations and constraints
- How each variable can support or inform network construction

---

## 6. Network Design

Develop a strategy to transform the dataset into one or more network structures. For each 
proposed network, define the following:

### Network Type

Specify whether the network is a:
- Simple Network
- Bipartite Network
- Multilayer Network

Justify the choice.

---

### Nodes

Explicitly define what constitutes a node. Examples include: users, platforms, countries, 
owners, or usage categories.

---

### Links (Edges)

Explicitly define what constitutes an edge. Examples include: shared platform, shared 
behavioral profile, shared country, similar daily usage time, shared usage category, or 
similar verification status.

---

### Link Generation Criteria

Explain mathematically or logically how connections between nodes are established. Example:

> Two users are connected if:
> - The difference in their Daily Time Spent is below a defined threshold; OR
> - They share both the same country and the same platform; OR
> - They belong to the same primary usage category.

---

### Alternative Network Designs

Propose at least three alternative designs:

1. One simple network
2. One bipartite network
3. One multilayer network

For each, explain its advantages and limitations.

---

## 7. Methodology

**This section must be very detailed.**

### Research Approach

Quantitative, qualitative, or mixed. Justify the choice.

---

### Research Design

Specify whether the study is:
- Exploratory
- Descriptive
- Predictive

Explain why this design is appropriate for the research question and the data.

---

### Data Acquisition

Explain the process for downloading the dataset from Kaggle using `kagglehub`.

---

### Data Cleaning

Detail the procedures for handling:
- Missing values
- Duplicate records
- Outliers
- Categorical encoding
- Date formatting and parsing

---

### Feature Engineering

Propose and justify the creation of additional derived variables, such as:

- Account age (computed from Date Joined)
- User engagement categories (based on Daily Time Spent)
- Daily activity groups
- Country-based clusters
- Behavioral profile categories

Explain why each derived variable is useful for the network analysis.

---

### Network Construction Pipeline

Provide a detailed, step-by-step pipeline. Example structure:

1. Import the dataset
2. Clean and preprocess the data
3. Engineer new features
4. Compute similarity measures between records
5. Generate an adjacency matrix based on defined criteria
6. Construct the graph structure using a network library
7. Compute network metrics
8. Visualize the network

---

### Validation

Explain how the network will be validated, including:

- Robustness checks
- Sensitivity analysis on similarity thresholds
- Network quality assessment metrics

---

### Ethical Considerations

Discuss the ethical implications of the study, including:

- The use of synthetic data and what it does and does not resolve in terms of privacy
- Potential algorithmic biases present in the simulation design
- Limitations and responsible interpretations of findings

---

## 8. Network Analysis Techniques

For each of the following techniques, explain what it measures and why it is appropriate for 
this specific project:

- Degree Centrality
- Betweenness Centrality
- Closeness Centrality
- Eigenvector Centrality
- Community Detection
- Network Density
- Clustering Coefficient
- Connected Components Analysis
- Influence Analysis

---

## 9. Text Mining Component

Although the dataset contains no text variables, propose an enrichment strategy using 
external data sources.

Identify and justify relevant APIs or public data sources, such as:
- Twitter/X API
- Reddit API
- YouTube Data API
- Google Trends
- News APIs

For each external source, explain:
- How the data can be retrieved and merged with the existing dataset
- Which NLP techniques would be applied (e.g., TF-IDF, Latent Dirichlet Allocation, 
  sentiment analysis, keyword extraction, topic modeling)
- How the resulting text-derived features integrate with the network structure

---

## 10. Tools and Technologies

Explain the specific role each of the following tools plays in this project:

- Python (core language and scripting)
- NetworkX (network construction and metric computation)
- Gephi (interactive network visualization)
- Neo4j (graph database storage and querying)
- Pandas (data manipulation and preprocessing)
- Scikit-learn (similarity computation and clustering)
- NLTK / spaCy (natural language processing)
- R (statistical validation, if applicable)

---

## 11. Expected Results

Describe the anticipated findings in terms of:

- Identifiable user communities and behavioral clusters
- High-centrality nodes and their interpretations
- Geographic patterns in platform usage
- Platform-level engagement structures
- Potential influence hierarchies
- Surprising or non-obvious patterns the analysis might reveal

---

## 12. Feasibility Analysis

Evaluate the project across the following dimensions:

- Data availability: Is the dataset accessible and sufficient?
- Complexity: How computationally demanding is the proposed design?
- Implementation effort: What level of technical expertise and time is required?
- Technical limitations: What constraints does the synthetic dataset impose?
- Time requirements: Is this achievable within a course project timeline?
- Difficulty score: Provide a score from 1 (trivial) to 10 (highly complex) with 
  justification.

Conclude with an overall feasibility assessment.

---

# FINAL INSTRUCTIONS

- Search for prior studies and academic references before generating the proposal.
- Do not produce generic, template-style responses.
- Prioritize methodological rigor over breadth.
- Use formal academic language throughout.
- Ground every section in the actual variables of the dataset.
- Justify every methodological decision explicitly.