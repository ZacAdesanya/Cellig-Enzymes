# GHGDCONL_00376 - ESM Atlas / ESMFold2 comments

Source: Biohub ESM Atlas (biohub.ai/esm/protein/atlas), queried 2026-12-14
Tier: Tier 2 | Treatment: LDPE | Length: 409 aa | Atlas hash: 784d429e6ef4727459bebd60bf4115d5

**Atlas status:** Not in Atlas (folded on demand)

| Metric | Value |
|---|---|
| pTM | 0.344 |
| Mean pLDDT | 0.838 (0-1 scale) |

## Atlas comment (as returned by the Atlas assistant)
This 409-residue sequence was folded on-demand by ESMFold2 and is not currently in the Atlas. The confidence metrics are split: mean pLDDT is high (0.84), suggesting locally well-ordered secondary structure, but pTM is low (0.34), indicating the global fold topology is uncertain — a pattern typical of extended coiled-coil proteins where individual helices are confidently predicted but the overall chain arrangement is not.

The [ESMC](https://biohub.ai/models/esmc) SAE features tell a consistent story: the top features (at high reliability) all point to extended coiled-coil architecture — heptad-repeat amphipathic helices spanning nearly the full length of the sequence (residues 1–409). Features like "Extended coiled-coil oligomerization scaffolds" and "Coiled-coil heptad repeats" dominate, with signal-transducing and juxtamembrane coiled-coil themes also present. The C-terminal region (~residues 350–409) shows weaker coiled-coil signal, possibly a disordered or compositionally distinct tail.

Would you like to search for similar protein clusters in the Atlas to explore what biological contexts this coiled-coil architecture appears in? If you need to fold larger variants or analyze this as part of a complex, [Fold on biohub.ai](https://biohub.ai/tools/fold) supports multimers as well.

## Top ESMC SAE features
- Extended coiled-coil oligomerization scaffolds: 1.43 (regions: 1-409 peak 18)
- Coiled-coil heptad repeats: 1.13 (regions: 1-351 peak 246)
- Extended amphipathic helical repeats: 0.79 (regions: 4-409 peak 333)
- Coiled-coil oligomerization scaffolds: 0.77 (regions: 2-366 peak 81)
- Coiled-coil rod scaffolds: 0.72 (regions: 1-348 peak 232)
- Signal-transducing coiled-coil stalks: 0.71 (regions: 2-349 peak 42)
- Long oligomeric coiled-coil stalks: 0.69 (regions: 1-339 peak 93, 346-346 peak 346)
- Elongated coiled-coil scaffolds: 0.67 (regions: 1-347 peak 198)
- Juxtamembrane coiled-coil arms: 0.66 (regions: 1-170 peak 97, 198-351 peak 329, 187-192 peak 187, 176-181 peak 176)
- Coiled-coil heptad stripe: 0.66 (regions: 2-345 peak 113)
