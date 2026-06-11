import random
import json

print("Step 1: Synthesizing interconnected 30-Paper Research Network...")

# -------------------------
# Domains
# -------------------------
domains = {
    "CV": (
        "Computer Vision",
        "Visual intelligence and spatial feature processing."
    ),
    "NLP": (
        "Natural Language Processing",
        "Computational linguistics and sequential text parsing."
    ),
    "Graph_AI": (
        "Geometric Deep Learning",
        "Graph-structured data processing and non-Euclidean analytics."
    )
}

# -------------------------
# Methodologies
# -------------------------
methodologies = {
    "Transformers": (
        "Transformer Architectures",
        "Self-attention mechanisms optimized for parallel sequence modeling."
    ),
    "CNNs": (
        "Convolutional Neural Networks",
        "Mathematical weight-sharing kernels optimized for spatial grid arrays."
    ),
    "GNNs": (
        "Graph Neural Networks",
        "Message-passing node-state configurations optimized for relational topologies."
    ),
    "CL": (
        "Contrastive Learning",
        "Self-supervised vector alignment maximizing mutual information across positive pairs."
    )
}

# -------------------------
# Authors
# -------------------------
authors = [
    "Dr_Y_Bengio",
    "Dr_G_Hinton",
    "Dr_Y_LeCun",
    "Dr_A_Vaswani",
    "Dr_J_Leskovec"
]

# -------------------------
# Research Papers
# -------------------------
paper_titles = [

    # Computer Vision
    ("ResNet-3D: Residual Grids for Spatial Volumetric Analysis", "CV", "CNNs", "Dr_Y_LeCun"),
    ("ViT-Scale: Scaling Vision Transformers for Dense Prediction", "CV", "Transformers", "Dr_A_Vaswani"),
    ("SimCLR-V3: Contrastive Frameworks for Self-Supervised Vision", "CV", "CL", "Dr_G_Hinton"),
    ("Masked Autoencoders Are Scalable Vision Visualizers", "CV", "Transformers", "Dr_Y_LeCun"),
    ("NeRF-Graph: Neural Radiance Fields on Graph Topologies", "CV", "GNNs", "Dr_J_Leskovec"),
    ("Real-Time Semantic Segmentation via Dilated Spatial Kernels", "CV", "CNNs", "Dr_Y_LeCun"),
    ("Cross-Modal Vector Alignment in Generative Vision Spaces", "CV", "CL", "Dr_G_Hinton"),
    ("Attention-Driven Object Detection in High-Resolution Imagery", "CV", "Transformers", "Dr_A_Vaswani"),
    ("Unsupervised Visual Representation via Contrastive Residuals", "CV", "CL", "Dr_G_Hinton"),
    ("Geometry-Aware Convolutions for 3D Point Cloud Processing", "CV", "CNNs", "Dr_J_Leskovec"),

    # NLP
    ("BERT-Large: Pre-training of Deep Bidirectional Transformers", "NLP", "Transformers", "Dr_A_Vaswani"),
    ("GPT-Next: Autoregressive Language Modeling at Scale", "NLP", "Transformers", "Dr_A_Vaswani"),
    ("Contrastive Sentence Embeddings via Semantic Invariance", "NLP", "CL", "Dr_Y_Bengio"),
    ("Long-Short Sequence Parsing via Linear Attention Windows", "NLP", "Transformers", "Dr_A_Vaswani"),
    ("Text-Graph Recurrent Transformers for Structured Document Analysis", "NLP", "GNNs", "Dr_J_Leskovec"),
    ("Exploring the Limits of Self-Supervised Machine Translation", "NLP", "CL", "Dr_Y_Bengio"),
    ("Dependency-Parsing Convolutions for Low-Resource Languages", "NLP", "CNNs", "Dr_Y_LeCun"),
    ("Token-Free Language Representations via Character-Level Processing", "NLP", "Transformers", "Dr_Y_Bengio"),
    ("Retrieval-Augmented Transformers for Dynamic Knowledge Graphs", "NLP", "Transformers", "Dr_J_Leskovec"),
    ("Evaluating Prompt Calibration Metrics in LLM Quantization", "NLP", "Transformers", "Dr_Y_Bengio"),

    # Graph AI
    ("GCN-V2: Scalable Graph Convolutional Networks via Node Sampling", "Graph_AI", "GNNs", "Dr_J_Leskovec"),
    ("Graph Attention Networks with Multi-Head Structural Alignment", "Graph_AI", "Transformers", "Dr_A_Vaswani"),
    ("Self-Supervised Graph Contrastive Learning via Subgraph Masking", "Graph_AI", "CL", "Dr_Y_Bengio"),
    ("Message-Passing Frameworks for Heterogeneous Molecular Topologies", "Graph_AI", "GNNs", "Dr_G_Hinton"),
    ("Graph Convolutions Meet Vision Transformers: A Unified Review", "Graph_AI", "Transformers", "Dr_Y_LeCun"),
    ("Temporal Graph Networks for Dynamic Relational Interaction Stream", "Graph_AI", "GNNs", "Dr_J_Leskovec"),
    ("Inductive Representation Learning on Large-Scale Social Webs", "Graph_AI", "GNNs", "Dr_J_Leskovec"),
    ("Contrastive Node Clustering via Graph Diffusion Wavelets", "Graph_AI", "CL", "Dr_G_Hinton"),
    ("Deep Generative Models for Graph Structure Deconvolution", "Graph_AI", "CNNs", "Dr_Y_LeCun"),
    ("Scalable Graph Neural Architecture Search via Gradient Descent", "Graph_AI", "GNNs", "Dr_Y_Bengio")
]

nodes_dict = {}
edges_set = set()

# -------------------------
# Domain Nodes
# -------------------------
for dom_key, (dom_name, dom_desc) in domains.items():
    nodes_dict[dom_name] = {
        "group": "Domain",
        "category": "Academic Field",
        "rec": "Review literature cross-sections to find multi-disciplinary opportunities."
    }

# -------------------------
# Methodology Nodes
# -------------------------
for meth_key, (meth_name, meth_desc) in methodologies.items():
    nodes_dict[meth_name] = {
        "group": "Methodology",
        "category": "Core Algorithm",
        "rec": "Benchmark runtime and performance characteristics."
    }

# -------------------------
# Author Nodes
# -------------------------
for author in authors:
    nodes_dict[author] = {
        "group": "Author",
        "category": "Principal Investigator",
        "rec": "Analyze collaboration and citation impact."
    }

# -------------------------
# Paper Nodes + Metadata Links
# -------------------------
for title, dom_key, meth_key, author in paper_titles:

    domain_name = domains[dom_key][0]
    method_name = methodologies[meth_key][0]

    nodes_dict[title] = {
        "group": "Paper",
        "category": f"Published under {domain_name}",
        "rec": "Evaluate novelty and citation influence."
    }

    edges_set.add((title, domain_name, "BELONGS_TO"))
    edges_set.add((title, method_name, "UTILIZED"))
    edges_set.add((author, title, "AUTHORED"))

# -------------------------
# Citation Links
# -------------------------
for i in range(5, len(paper_titles)):

    current_title = paper_titles[i][0]
    current_domain = paper_titles[i][1]

    previous_papers = paper_titles[:i]

    same_domain_pool = [
        p[0]
        for p in previous_papers
        if p[1] == current_domain
    ]

    cross_domain_pool = [
        p[0]
        for p in previous_papers
        if p[1] != current_domain
    ]

    citations = []

    if same_domain_pool:
        citations.extend(
            random.sample(
                same_domain_pool,
                k=min(
                    len(same_domain_pool),
                    random.randint(1, 3)
                )
            )
        )

    if cross_domain_pool and random.random() > 0.6:
        citations.append(random.choice(cross_domain_pool))

    for cited_paper in citations:
        if current_title != cited_paper:
            edges_set.add(
                (current_title, cited_paper, "CITES")
            )

# -------------------------
# Build JSON
# -------------------------
json_data = {
    "nodes": [
        {
            "id": node_name,
            "group": meta["group"],
            "category": meta["category"],
            "rec": meta["rec"]
        }
        for node_name, meta in nodes_dict.items()
    ],
    "links": [
        {
            "source": src,
            "target": tgt,
            "label": rel
        }
        for src, tgt, rel in edges_set
    ]
}

# -------------------------
# Save JSON
# -------------------------
with open("network_data.json", "w", encoding="utf-8") as f:
    json.dump(json_data, f, indent=4)

print(
    f"✅ Literature Citation Network mapped successfully! "
    f"Calculated {len(nodes_dict)} nodes and "
    f"{len(edges_set)} structural paths."
)