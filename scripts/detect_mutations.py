#!/usr/bin/env python3
# detect_mutations.py
# Usage: source bioinfo_env/bin/activate
#        cd SARS_Project
#        python detect_mutations.py

from Bio import AlignIO
import collections
import csv
import os
import sys

ALIGN_FILE = "DATA/aligned_sequences.fasta"
OUT_CSV = "DATA/mutations_sarscov2.csv"
OUT_PNG = "DATA/top_mutations.png"
TOP_N = 30  # nombre de mutations à afficher sur le graphique

# Vérifications basiques
if not os.path.exists(ALIGN_FILE):
    print(f"Erreur: fichier d'alignement introuvable : {ALIGN_FILE}")
    sys.exit(1)

# Lire l'alignement (FASTA aligné)
alignment = AlignIO.read(ALIGN_FILE, "fasta")
if len(alignment) < 2:
    print("Erreur: il faut au moins 2 séquences (référence + 1 autre).")
    sys.exit(1)

# Référence = première séquence de l'alignement
ref_id = alignment[0].id
ref_seq = str(alignment[0].seq).upper()
L = len(ref_seq)
print(f"Référence: {ref_id} (longueur alignement = {L})")
# Dictionnaire pour stocker mutations par séquence
mutations_dict = {}
# Compteur global des mutations (ex: 'C241T')
global_counter = collections.Counter()

# Parcourir toutes les séquences (sauter la référence)
for record in alignment[1:]:
    seq_id = record.id
    seq = str(record.seq).upper()
    muts = []
    # vérifier même longueur (sécurité)
    if len(seq) != L:
        print(f"Warning: longueur différente pour {seq_id} ({len(seq)} != {L}), on utilise min.")
    for i, (r, s) in enumerate(zip(ref_seq, seq), start=1):
        # ignorer gaps et inconnues dans la séquence comparée
        if s in ("-", "N"):
            continue
        # si base differente => substitution
        if r != s and r in ("A","T","C","G") and s in ("A","T","C","G"):
            mut = f"{r}{i}{s}".lower()  # format c241t (minuscule comme toi)
            muts.append(mut)
            global_counter[mut] += 1
    mutations_dict[seq_id] = muts

# Écrire CSV de sortie
os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
with open(OUT_CSV, "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Sequence_ID","Num_Mutations","Mutations"])
    for seq_id, muts in mutations_dict.items():
        writer.writerow([seq_id, len(muts), "; ".join(muts)])

print(f"✅ CSV écrit : {OUT_CSV}")

# Faire un petit résumé et créer un graphique si matplotlib disponible
try:
    import matplotlib.pyplot as plt
    # Préparer les données pour le top mutations
    most_common = global_counter.most_common(TOP_N)
    if most_common:
        muts, counts = zip(*most_common)
        plt.figure(figsize=(10,6))
        plt.bar(range(len(muts)), counts)
        plt.xticks(range(len(muts)), muts, rotation=90)
        plt.xlabel("Mutation (refPosAlt)")
        plt.ylabel("Occurrences")
        plt.title(f"Top {len(muts)} mutations (parmi {sum(global_counter.values())} occurrences totales)")
        plt.tight_layout()
        plt.savefig(OUT_PNG)
        plt.close()
        print(f"✅ Graphique des top mutations écrit : {OUT_PNG}")
    else:
        print("Info: aucune mutation détectée (global_counter vide).")
except Exception as e:
    print("Info: matplotlib non disponible ou erreur graphique :", e)

# Afficher un petit résumé dans la console
total_seqs = len(mutations_dict)
total_muts = sum(len(v) for v in mutations_dict.values())
unique_mutations = len(global_counter)
print("Résumé:")
print(f"  Séquences analysées (excl. référence): {total_seqs}")
print(f"  Mutations totales détectées: {total_muts}")
print(f"  Mutations uniques: {unique_mutations}")
print("Top 10 mutations (si disponibles):")
for mut, cnt in global_counter.most_common(10):
    print(f"  {mut} : {cnt}")
