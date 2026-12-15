# AENOLBKE_00303 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: Cellulose | Length: 278 aa | Atlas hash: fe7cc0ee97d0aeeb03f518d16dfce8a2

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.151 |
| Mean pLDDT | 0.743 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 278-residue sequence was predicted using ESMFold2 but is not currently in the Atlas (no cluster membership data available). The confidence metrics tell an interesting story: mean pLDDT of 0.74 is nominally high, but the pTM of 0.15 is extremely low, indicating the model sees essentially no coherent global tertiary structure — consistent with an intrinsically disordered protein rather than a folded domain.

The [ESMC](https://biohub.ai/models/esmc) SAE features (all in the moderate reliability range, 0.45–0.82) reinforce this: the dominant signals are Ser/Thr/Arg-rich targeting leaders, Ser/Thr/Gly-rich intrinsically disordered regions, and low-complexity flexible segments with Arg/Pro/Gly enrichment. These fire broadly across the full sequence, particularly a large low-complexity stretch from residue 41 to the C-terminus. The sequence composition itself — with runs of AAAA, RRRR, and PPPAP — is visually consistent with this disordered, low-complexity character.

Would you like to search the Atlas for similar clusters using [ESMC](https://biohub.ai/models/esmc) SAE feature similarity, or is there a specific aspect of this sequence you'd like to explore further?

## Top ESMC SAE features
- Ser/Thr/Arg-rich targeting leaders: 0.82 (regions: 2-26 peak 5, 32-32 peak 32, 63-64 peak 63, 69-72 peak 72, 183-186 peak 184, 147-168 peak 160, 41-41 peak 41, 222-222 peak 222, 276-277 peak 277, 227-227 peak 227)
- Ser/Thr/Gly-rich IDRs: 0.77 (regions: 23-24 peak 23, 5-16 peak 12, 67-67 peak 67, 35-38 peak 35, 43-43 peak 43, 175-175 peak 175, 160-163 peak 160, 126-126 peak 126, 115-115 peak 115)
- Low-complexity flexible segments: 0.77 (regions: 41-278 peak 255, 2-7 peak 2)
- Signal peptides and coiled-coils: 0.65 (regions: 17-28 peak 24, 2-9 peak 3, 209-216 peak 213, 108-108 peak 108)
- Short disordered amphipathic helices: 0.61 (regions: 1-39 peak 7, 73-76 peak 74, 181-188 peak 183, 152-159 peak 159, 165-169 peak 169, 47-48 peak 48, 233-233 peak 233, 65-66 peak 65)
- Tryptophan residue detector: 0.54 (regions: 126-126 peak 126, 155-155 peak 155, 88-88 peak 88, 9-9 peak 9)
- Basic disordered N-termini with SLiMs: 0.53 (regions: 46-278 peak 233, 27-40 peak 30, 1-15 peak 10)
- Disordered juxtamembrane C-terminal tails: 0.51 (regions: 243-277 peak 275, 236-236 peak 236)
- Cysteine-centered motif signal: 0.51 (regions: 157-157 peak 157, 32-32 peak 32, 48-48 peak 48, 78-78 peak 78, 180-180 peak 180, 195-195 peak 195)
- Polyanion-binding low-complexity patches: 0.45 (regions: 177-180 peak 180, 95-96 peak 96, 51-51 peak 51, 46-46 peak 46, 14-14 peak 14, 127-127 peak 127, 156-156 peak 156, 266-266 peak 266, 133-133 peak 133, 276-276 peak 276)
