# AENOLBKE_00631 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Cellulose | Length: 280 aa | Atlas hash: 4353d0881602537a8dfd588ec73f69ea

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.258 |
| Mean pLDDT | 0.646 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 280-residue sequence was predicted using ESMFold2 with a low pTM of 0.26 and a medium mean pLDDT of 0.65 — the overall topology confidence is low, likely because the N-terminal region (roughly residues 1–180) is heavily charged and arginine/proline-rich, which tends to be disordered and hurts global fold confidence. The protein is not currently in the Atlas (no cluster membership data available).

The [ESMC](https://biohub.ai/models/esmc) SAE features tell an interesting two-domain story: multiple high-confidence CBS/Bateman domain features fire across residues ~43–232, suggesting tandem nucleotide-sensing regulatory modules; and in the C-terminal stretch (~residues 187–281), pore-lining and aromatic-rich transmembrane helix features activate, pointing to a membrane-spanning segment. This architecture — cytosolic CBS regulatory domain(s) feeding into TM helices — is characteristic of CBS-domain-containing ion transporters (e.g. MgtE-type Mg²⁺ channels or related families).

Would you like to search for similar clusters in the Atlas using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity to find related transporters or regulators?

## Top ESMC SAE features
- Alpha-helical scaffold and functional residues: 1.46 (regions: 1-198 peak 14)
- Cytosolic CBS/RCK modules: 1.29 (regions: 1-247 peak 199)
- Tandem CBS regulatory domains: 0.98 (regions: 113-158 peak 128, 174-213 peak 194, 43-73 peak 60, 80-99 peak 89, 7-14 peak 10, 22-25 peak 22, 1-2 peak 1)
- CBS repeat core motif: 0.96 (regions: 140-157 peak 154, 77-97 peak 87, 16-20 peak 16, 25-31 peak 28, 120-123 peak 123, 4-5 peak 5, 131-131 peak 131, 183-183 peak 183)
- CBS/Bateman and CBS-like motifs: 0.90 (regions: 125-158 peak 137, 62-86 peak 76, 192-232 peak 199, 97-98 peak 97, 110-111 peak 110, 163-165 peak 163, 170-170 peak 170, 7-7 peak 7, 103-105 peak 105, 19-19 peak 19)
- Nucleotide sensing tandem CBS domains: 0.87 (regions: 1-281 peak 82)
- Ligand-sensing helix–loop–β junctions: 0.84 (regions: 80-170 peak 158, 21-26 peak 24, 33-38 peak 36, 9-13 peak 12, 69-72 peak 72, 1-1 peak 1, 188-189 peak 189, 175-180 peak 175, 48-50 peak 50, 61-64 peak 63)
- Pore-lining transmembrane helices: 0.83 (regions: 187-281 peak 243)
- TM6-7 cytosolic loop motif: 0.81 (regions: 180-213 peak 199, 262-281 peak 276)
- Core aromatic-rich transmembrane helices: 0.76 (regions: 206-273 peak 235)
