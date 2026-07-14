# MIT653 - Social Network Analytics

## Course Overview
Social Network Analytics covers the analysis of social structures through network and graph theories. It examines how relationships between entities (individuals, organizations, web pages) influence behavior, information flow, and outcomes using computational methods.

## Course Objectives
- Understand social network analysis (SNA) fundamentals and graph theory
- Learn metrics for analyzing network structure and influence
- Apply community detection algorithms
- Analyze information diffusion and virality
- Use SNA tools for practical data analysis
- Understand ethical considerations in social network data

---

## Topic 1: Fundamentals of Social Network Analysis

### Definition and Core Concepts
- **Social Network**: Set of actors (nodes) and relationships (edges) between them
- **SNA**: Study of social structures using network and graph theory

### Key Terminology
- **Node (Vertex)** - Actor in the network (person, organization, webpage)
- **Edge (Link/Tie)** - Relationship between two nodes
- **Directed Graph** - Edges have direction (Twitter follows)
- **Undirected Graph** - Edges have no direction (Facebook friendship)
- **Weighted Graph** - Edges have strength values
- **Degree** - Number of edges connected to a node

### Types of Networks
1. **Social Networks** - Facebook, Twitter, LinkedIn
2. **Information Networks** - Citation networks, web graph
3. **Technological Networks** - Internet, power grid
4. **Biological Networks** - Protein interactions, neural networks

### Graph Representation
- **Adjacency Matrix** - A[i][j] = 1 if edge exists
- **Edge List** - List of (node_i, node_j) pairs
- **Adjacency List** - Each node stores list of neighbors

### Properties of Real Networks
- **Small World** - Short paths between nodes (Milgram's experiment: 6 degrees)
- **Scale-Free** - Degree distribution follows power law (few hubs, many low-degree)
- **High Clustering** - Friends of friends tend to be connected
- **Assortative Mixing** - Similar nodes connect to each other (homophily)

---

## Topic 2: Network Measures and Metrics

### Centrality Measures

| Measure | Description | Formula/Meaning |
|---------|-------------|-----------------|
| **Degree Centrality** | Number of direct connections | C_D(v) = deg(v) / (n-1) |
| **Closeness Centrality** | How close to all other nodes | C_C(v) = (n-1) / Σ d(v,u) |
| **Betweenness Centrality** | How often node lies on shortest paths | C_B(v) = Σ (σ_st(v) / σ_st) |
| **Eigenvector Centrality** | Influential neighbors = influential node | Principal eigenvector of adjacency matrix |
| **PageRank** | Random surfer probability | Web search ranking algorithm |

### Degree Centrality
- Measures immediate influence/activity
- High degree = many direct connections
- In directed networks: in-degree (popularity), out-degree (gregariousness)

### Closeness Centrality
- Measures how fast information reaches others
- High closeness = efficient broadcaster
- Computed as inverse of sum of shortest path distances

### Betweenness Centrality
- Measures bridge/broker role
- High betweenness = controls information flow
- Critical for network connectivity

### Eigenvector Centrality
- Google's PageRank is variant
- High eigenvector = connected to important nodes
- Recursive: importance flows from neighbors

### Other Important Metrics

**Network Density**
- Actual edges / possible edges
- Dense: many connections; Sparse: few connections

**Average Path Length**
- Mean distance between all node pairs
- Small world: L ~ ln(n)

**Clustering Coefficient**
- Measure of how complete neighborhoods are
- C_v = triangles at v / triples at v

**Diameter**
- Longest shortest path in network
- Small world networks have small diameter

**Homophily (Assortativity)**
- Tendency of similar nodes to connect
- Measured by assortativity coefficient (-1 to 1)

---

## Topic 3: Community Detection

### Definition
- Community: Group of nodes with dense internal connections and sparse external connections

### Community Detection Algorithms

| Algorithm | Type | Description |
|-----------|------|-------------|
| **Girvan-Newman** | Divisive | Remove edges with highest betweenness iteratively |
| **Louvain** | Agglomerative | Maximize modularity, fast for large networks |
| **Label Propagation** | Diffusion-based | Nodes adopt label of majority neighbors |
| **K-Clique Percolation** | Overlapping | Find k-clique communities (allow overlap) |
| **Spectral Clustering** | Matrix-based | Use eigenvectors of Laplacian matrix |

### Modularity (Q)
- Measure of community quality
- Q = (1/2m) * Σ [A_ij - (k_i*k_j/2m)] * δ(c_i, c_j)
- Range: -1 to 1 (higher = better)
- Q > 0.3 indicates significant community structure

### Girvan-Newman Algorithm
1. Calculate edge betweenness for all edges
2. Remove edge with highest betweenness
3. Recalculate betweenness
4. Repeat until no edges remain
5. Build dendrogram of splits
6. Choose partition with highest modularity

### Louvain Algorithm
- Fast, handles millions of nodes
- Phase 1: Optimize modularity locally
- Phase 2: Aggregate communities into super-nodes
- Repeat until modularity cannot improve

### Overlapping Communities
- Nodes can belong to multiple communities
- Realistic for social networks (family, work, hobby)
- Algorithms: Clique Percolation, BIGCLAM, DEMON

### Community Evaluation
- **Ground truth** - Compare with known labels (NMI, ARI)
- **Internal validation** - Modularity, conductance, cut ratio
- **External validation** - Compare with metadata attributes

---

## Topic 4: Information Diffusion and Influence

### Information Diffusion Models

**Linear Threshold Model**
- Each node has activation threshold
- Node activates when proportion of active neighbors exceeds threshold
- Simulates complex contagion (requires multiple exposures)

**Independent Cascade Model**
- Each activated node gets one chance to activate neighbors
- Activation probability per edge (p_uv)
- Simulates simple contagion (one exposure may suffice)

**SIR Epidemic Model**
- Susceptible → Infected → Recovered
- Used for disease spread and viral content
- R0 (basic reproduction number) > 1 = epidemic

### Factors Affecting Diffusion
- **Network structure** - Hub nodes amplify spread
- **Content virality** - Emotional content spreads faster
- **Timing** - Initial burst, decay over time
- **Weak ties** - Bridge between communities enable cross-group spread
- **User influence** - Influencers drive adoption

### Influence Maximization
- Problem: Find k nodes to seed for maximum spread
- **Greedy Algorithm** (Kempe-Kleinberg-Tardos)
  - Add node with highest marginal gain iteratively
  - Provably (1-1/e) approximation to optimal
- **Degree Heuristic** - Pick highest degree nodes
- **PageRank - Pick high PageRank nodes
- **Cost-Aware** - Budget constraints on influence campaigns

### Measuring Influence
- **In-degree** - Number of followers
- **Retweets/Shares** - Content propagation
- **Engagement rate** - Likes, comments per post
- **Klout Score** - Composite influence metric
- **Network-based** - Betweenness, PageRank in interaction graph

### Opinion Dynamics
- **Voter Model** - Nodes adopt neighbor's opinion randomly
- **DeGroot Model** - Consensus through repeated averaging
- **Bounded Confidence** - Only interact with similar opinions
- **Polarization** - Echo chambers and filter bubbles

---

## Topic 5: Social Network Data Collection and Analysis Tools

### Data Sources

**Platform APIs**
- Twitter API (tweets, follows, mentions)
- Facebook Graph API (pages, groups - limited)
- LinkedIn API (professional network data)
- Reddit API (subreddits, posts, comments)

**Web Scraping**
- Beautiful Soup, Scrapy (Python)
- Selenium for dynamic content
- Ethical considerations: robots.txt, terms of service

**Public Datasets**
- Stanford SNAP (snap.stanford.edu)
- Konect (konect.cc)
- UCI Network Data Repository

### Analysis Tools

**Python Libraries**
- **NetworkX** - Full SNA functionality
- **igraph** - Fast graph algorithms (C core, Python bindings)
- **PyG (PyTorch Geometric)** - Deep learning on graphs
- **graph-tool** - High-performance SNA

**Specialized SNA Tools**
- **Gephi** - Interactive visualization (Java-based)
- **UCINet** - Comprehensive SNA (GUI-based)
- **Pajek** - Large network analysis (Slovenia)
- **Cytoscape** - Originally bioinformatics, now general

**Visualization Tools**
- **Gephi** - Force-directed layouts, community coloring
- **D3.js** - Web-based interactive graphs
- **Cytoscape.js** - Graph visualization in browser
- **Plotly** - Python graph visualization

### Data Preprocessing
- Data cleaning (remove bots, spam)
- Handle missing data
- Anonymize sensitive information
- Filter by time window
- Aggregate to desired granularity

### Network Sampling
- Node sampling (random, snowball)
- Edge sampling (random, random walk)
- Subgraph sampling (induced subgraph)
- Challenges: preserving network properties

---

## Topic 6: Applications and Ethics

### Applications

**Marketing and Advertising**
- Influencer identification
- Viral marketing campaigns
- Customer segmentation
- Brand sentiment analysis

**E-commerce and Recommendations**
- Social recommendation systems
- Collaborative filtering
- Friend-based product suggestions

**Healthcare**
- Disease spread modeling (COVID-19)
- Identifying at-risk populations
- Patient community detection
- Information diffusion for health campaigns

**Counter-terrorism and Fraud Detection**
- Terrorist network identification
- Money laundering detection via transaction networks
- Fake account and bot detection
- Phone call analysis patterns

**Politics and Public Opinion**
- Election prediction via social media
- Political polarization analysis
- Fake news and misinformation detection
- Opinion leader identification

**Organizational Networks**
- Expertise location
- Communication efficiency
- Team structure optimization
- Knowledge flow analysis

### Ethical Considerations

**Privacy**
- Informed consent for data collection
- De-anonymization risks (Netflix Prize case)
- Aggregation vs. individual privacy
- Data retention policies

**Bias**
- Sampling bias (social media ≠ population)
- Algorithmic bias in recommendation
- Echo chamber reinforcement
- Confirmation bias amplification

**Misuse**
- Surveillance and social control
- Manipulation of public opinion (Cambridge Analytica)
- Discrimination based on social connections
- Filter bubbles reducing diverse viewpoints

**Regulatory Framework**
- GDPR (General Data Protection Regulation)
- CCPA (California Consumer Privacy Act)
- Platform API restrictions (post-Cambridge Analytica)

### Responsible SNA Practices
- Transparency in data collection
- Privacy-preserving analysis (differential privacy)
- Fair representation of findings
- Acknowledge limitations and biases
- Consider societal impact

---

## Important Exam Questions

1. Define social network analysis. Explain its key concepts: nodes, edges, directed vs undirected graphs.
2. Compare degree, closeness, betweenness, and eigenvector centrality with examples.
3. Explain the Girvan-Newman community detection algorithm with example.
4. How does the Louvain algorithm work? What makes it efficient for large networks?
5. Compare Linear Threshold and Independent Cascade diffusion models.
6. What is the influence maximization problem? Explain the greedy approximation algorithm.
7. Describe the small-world phenomenon and Milgram's experiment.
8. What are scale-free networks? Explain the power-law degree distribution.
9. Explain modularity (Q) and its role in community detection evaluation.
10. Discuss the ethical issues in social network analysis with examples.
11. How does PageRank work? How is it related to eigenvector centrality?
12. Explain homophily and its effects on network structure and information diffusion.
13. Compare NetworkX, Gephi, and igraph as SNA tools with their strengths.
14. Describe information cascades and factors that influence virality.
15. What is the difference between density and clustering coefficient?
16. How can social network analysis be applied to fraud detection?
17. Explain the SIR epidemic model in the context of information diffusion.
18. What are overlapping communities? Why are they important in real networks?
19. Discuss data collection methods for social network analysis and their challenges.
20. Explain the relationship between weak ties and information diffusion (Granovetter's theory).

---

## Key Definitions

| Term | Definition |
|------|------------|
| **Node** | Actor or entity in a network |
| **Edge** | Relationship or connection between nodes |
| **Degree** | Number of edges incident to a node |
| **Centrality** | Measure of a node's importance in the network |
| **Community** | Densely connected group within a network |
| **Modularity** | Quality measure of community partitions |
| **Homophily** | Tendency of similar nodes to connect |
| **Small World** | Network with short paths and high clustering |
| **Scale-Free** | Network with power-law degree distribution |
| **Diffusion** | Spread of information/behavior through network |
| **Bridge** | Edge connecting two otherwise separate groups |
| **Hub** | Node with very high degree (central connector) |
| **Triadic Closure** | Tendency for two friends to be connected through a third |
| **Weak Tie** | Relationship with infrequent/less close contact |
| **Echo Chamber** | Environment where beliefs are reinforced by repetition |

---

## References

1. Easley, D. & Kleinberg, J. (2010). *Networks, Crowds, and Markets*. Cambridge University Press.
2. Newman, M. (2018). *Networks*. 2nd Ed., Oxford University Press.
3. Wasserman, S. & Faust, K. (1994). *Social Network Analysis: Methods and Applications*. Cambridge University Press.
4. Barabasi, A.L. (2016). *Network Science*. Cambridge University Press.
5. Watts, D. (2003). *Six Degrees: The Science of a Connected Age*. W.W. Norton.
6. Kempe, D., Kleinberg, J. & Tardos, E. (2003). "Maximizing the spread of influence through a social network." *KDD*.
7. Leskovec, J., Rajaraman, A. & Ullman, J. (2014). *Mining of Massive Datasets*. Cambridge University Press.
8. Granovetter, M. (1973). "The Strength of Weak Ties." *American Journal of Sociology*.
9. Girvan, M. & Newman, M. (2002). "Community structure in social and biological networks." *PNAS*.
10. Blondel, V. et al. (2008). "Fast unfolding of communities in large networks." *Journal of Statistical Mechanics*.
