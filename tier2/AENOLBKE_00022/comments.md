# AENOLBKE_00022 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Cellulose | Length: 301 aa | Atlas hash: def1c3dadec7d42e2401fbcb0942b18b

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.344 |
| Mean pLDDT | 0.808 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 301 aa sequence was predicted using ESMFold2 but is not currently in the Atlas (no cluster membership data available). The confidence metrics are notably discordant: mean pLDDT is high (0.81) but pTM is low (0.34), which suggests locally well-ordered regions embedded in an overall structure that lacks a coherent global fold — likely due to the highly arginine/proline-rich stretch (roughly residues 140–280) that [ESMC](https://biohub.ai/models/esmc) cannot organize into a consistent tertiary arrangement.

The [ESMC](https://biohub.ai/models/esmc) SAE features paint a clear picture of the N-terminal half: three high-reliability features ("Venus flytrap ligand-binding lobe," "N-terminal periplasmic binding patch," and "Extracytoplasmic oxyanion-binding loops") all firing strongly across residues 40–268, alongside a Sec signal peptide / lipobox cleavage signal at residues 22–33. Together these point to a **bacterial periplasmic solute-binding protein (SBP) with a Venus flytrap / PBP fold**, likely a lipoprotein exported via the Sec pathway. The C-terminal Arg/Pro-rich tail is anomalous for this fold class and could represent a fusion, a sequencing artifact, or an intrinsically disordered region.

Would you like to search for similar clusters in the Atlas to see what natural proteins share this SBP-like signature? If you have additional sequences from the same experiment, you can also run [ESMC embeddings via the API](https://biohub.ai/api-reference) to analyze them at scale.

## Top ESMC SAE features
- Extracytoplasmic oxyanion-binding loops: 1.25 (regions: 96-236 peak 190, 81-83 peak 82, 52-59 peak 52)
- Venus flytrap ligand-binding lobe: 1.23 (regions: 197-268 peak 231, 187-190 peak 190)
- N-terminal periplasmic binding patch: 1.17 (regions: 40-110 peak 82, 29-32 peak 31)
- Sec signal peptide cleavage motif: 1.02 (regions: 22-28 peak 28)
- PBP/VFT loop-beta cleft junctions: 0.98 (regions: 118-151 peak 137, 95-100 peak 97, 179-182 peak 181, 169-169 peak 169)
- Early mature-domain N-terminal segment: 0.97 (regions: 40-173 peak 126)
- Lipoprotein lipobox N-terminus: 0.93 (regions: 26-44 peak 32)
- Pocket-flanking helical scaffold: 0.92 (regions: 81-117 peak 87, 253-260 peak 258, 125-134 peak 130, 232-234 peak 233, 59-63 peak 59)
- N-terminal starter β-strands: 0.91 (regions: 42-54 peak 48, 71-77 peak 74, 178-181 peak 179, 98-98 peak 98)
- Bacterial signal peptide cleavage site: 0.90 (regions: 30-33 peak 30)
