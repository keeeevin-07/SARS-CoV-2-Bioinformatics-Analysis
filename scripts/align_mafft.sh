#!/bin/bash

# Script d'alignement multiple avec MAFFT
# Auteur : Aymane Faraji
# Projet : SARS-CoV-2 Bioinformatics Analysis

INPUT="../DATA/all_sequences.fasta"
OUTPUT="../DATA/aligned_sequences.fasta"

echo "🔬 Alignement des séquences avec MAFFT..."
mafft --auto $INPUT > $OUTPUT

echo "✅ Alignement terminé : $OUTPUT"
