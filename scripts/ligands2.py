from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors, rdMolDescriptors
from meeko import MoleculePreparation, PDBQTWriterLegacy
# (linkage label, SMILES) - achiral model compounds (stereo unspecified; RDKit embeds one random diastereomer, seed 7)
L2={
 'SGE_b-O-4':('Syringyl beta-O-4 dimer','COc1cc(cc(OC)c1O)C(O)C(CO)Oc1ccccc1OC'),
 'DDC_b-5':('beta-5 phenylcoumaran','COc1cc(C=CCO)cc2c1OC(c1ccc(O)c(OC)c1)C2CO'),
 'biphenyl_5-5':('5-5 biphenyl dimer','COc1cc(CCCO)cc(c1O)-c1cc(CCCO)cc(OC)c1O'),
 'diarylether_4-O-5':('4-O-5 diaryl ether dimer','COc1cc(CCCO)ccc1Oc1cc(CCCO)cc(OC)c1O'),
 'benzylether_a-O-4':('alpha-O-4 benzyl aryl ether','COc1ccccc1OC(CCO)c1ccc(O)c(OC)c1'),
 'diarylpropane_b-1':('beta-1 diarylpropane','COc1cc(ccc1O)C(O)C(CO)c1ccc(O)c(OC)c1'),
 'LCC_feruloyl-glucose':('Lignin-carbohydrate ferulate ester','COc1cc(C=CC(=O)OCC2OC(O)C(O)C(O)C2O)ccc1O'),
 'vanillin':('Monomer (vanillin)','COc1cc(C=O)ccc1O'),
 'ferulic_acid':('Monomer (ferulic acid)','COc1cc(C=CC(=O)O)ccc1O'),
 'b-O-4_trimer':('beta-O-4 trimer','COc1ccccc1OC(CO)C(O)c1ccc(OC(CO)C(O)c2ccc(O)c(OC)c2)c(OC)c1'),
}
if __name__=='__main__':
    import json;info={}
    for k,(g,smi) in L2.items():
        m=Chem.AddHs(Chem.MolFromSmiles(smi)); assert AllChem.EmbedMolecule(m,randomSeed=7)==0; AllChem.MMFFOptimizeMolecule(m,maxIters=2000)
        m.SetProp('_Name',k); setups=MoleculePreparation().prepare(m)
        pdbqt,ok,err=PDBQTWriterLegacy.write_string(setups[0]); assert ok,err
        open(f'lig/{k}.pdbqt','w').write(pdbqt)
        info[k]=dict(cls=g,heavy=m.GetNumHeavyAtoms(),rotb=rdMolDescriptors.CalcNumRotatableBonds(m),mw=round(Descriptors.MolWt(Chem.RemoveHs(m)),1))
        print(k,info[k])
    json.dump(info,open('lig2_info.json','w'))
