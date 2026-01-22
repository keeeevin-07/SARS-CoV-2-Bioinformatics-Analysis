🧬 SARS-CoV-2 Bioinformatics Analysis

Multiple Sequence Alignment & Mutation Detection

📌 Project Overview

This project is a bioinformatics mini-project focused on the analysis of SARS-CoV-2 whole genome sequences.
The main goal is to identify nucleotide mutations by comparing multiple viral genomes to the reference sequence Wuhan-Hu-1 (NC_045512.2).

The workflow includes:

Multiple sequence alignment using MAFFT

Detection of nucleotide substitutions

Statistical summary of mutations

Visualization of the most frequent mutations

🧠 Objectives

Perform multiple sequence alignment (MSA) of SARS-CoV-2 genomes

Detect point mutations relative to a reference genome

Generate a mutation dataset (CSV)

Visualize top recurrent mutations

Build a reproducible bioinformatics pipeline

🛠️ Tools & Technologies

Linux (Ubuntu)

Python 3

MAFFT (multiple sequence alignment)

Biopython

Pandas

Matplotlib

Git & GitHub

📂 Project Structure
SARS-CoV-2-Bioinformatics-Analysis/
│
├── DATA/
│   ├── all_sequences.fasta        # Raw SARS-CoV-2 genomes
│   ├── aligned_sequences.fasta    # MAFFT aligned sequences
│   ├── mutations_sarscov2.csv     # Detected mutations
│   └── top_mutations.png          # Mutation frequency plot
│
├── scripts/
│   ├── align_mafft.sh             # Alignment script
│   └── detect_mutations.py        # Mutation detection script
│
└── results/

⚙️ Workflow

Input data: SARS-CoV-2 genomes in FASTA format

Alignment: Multiple sequence alignment using MAFFT

Mutation detection:

Reference-based comparison

Identification of nucleotide substitutions

Output generation:

CSV file summarizing mutations

Bar plot of top frequent mutations

📊 Example Results

Each sequence contains 20–45 mutations

Recurrent mutations detected:

C241T

C3037T

C14408T

A23406G (Spike protein)

Visualization generated in top_mutations.png

🚀 How to Run
# Step 1: Alignment
bash scripts/align_mafft.sh

# Step 2: Mutation detection
python3 scripts/detect_mutations.py

🎯 Skills Demonstrated

Genomic data handling

Multiple sequence alignment

Variant detection

Data analysis & visualization

Linux command line

Reproducible research

GitHub project organization

👤 Author

Aymane Faraji
Bioinformatics & Biosciences Student
📍 Morocco

📌 Notes

This project is for educational and portfolio purposes, demonstrating core bioinformatics concepts applied to real SARS-CoV-2 genomic data.
