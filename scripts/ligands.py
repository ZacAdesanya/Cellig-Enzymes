from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors, rdMolDescriptors
from meeko import MoleculePreparation, PDBQTWriterLegacy
L={
 'cellobiose':('Cellulose','C([C@@H]1[C@H]([C@@H]([C@H]([C@@H](O1)O[C@@H]2[C@H](O[C@H]([C@@H]([C@H]2O)O)O)CO)O)O)O)O'),
 'maltose':('Starch (Biobag)','C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)O[C@@H]2[C@H](OC([C@@H]([C@H]2O)O)O)CO)O)O)O)O'),
 'GGE_b-O-4':('Lignin beta-O-4 dimer','COc1ccccc1O[C@H](CO)[C@H](O)c1ccc(O)c(OC)c1'),
 'pinoresinol':('Lignin beta-beta dimer','COc1cc(ccc1O)[C@@H]1OC[C@H]2[C@@H]1CO[C@@H]2c1ccc(O)c(OC)c1'),
 'PBAT_BTBA':('PBAT fragment (Biobag)','COC(=O)c1ccc(cc1)C(=O)OCCCCOC(=O)CCCCC(=O)OC'),
 'BHBT':('PBAT hydrolysis product','OCCCCOC(=O)c1ccc(cc1)C(=O)OCCCCO'),
 'hexadecane':('LDPE oligomer','CCCCCCCCCCCCCCCC'),
}
if __name__=='__main__':
    for k,(g,smi) in L.items():
        m=Chem.AddHs(Chem.MolFromSmiles(smi)); AllChem.EmbedMolecule(m,randomSeed=7); AllChem.MMFFOptimizeMolecule(m,maxIters=2000)
        m.SetProp('_Name',k)
        pre=MoleculePreparation(); setups=pre.prepare(m)
        pdbqt,ok,err=PDBQTWriterLegacy.write_string(setups[0]); assert ok,err
        open(f'lig/{k}.pdbqt','w').write(pdbqt)
        print(k,g,'heavy',m.GetNumHeavyAtoms(),'rotb',rdMolDescriptors.CalcNumRotatableBonds(m),'MW',round(Descriptors.MolWt(Chem.RemoveHs(m)),1), Chem.FindMolChiralCenters(Chem.MolFromSmiles(smi),includeUnassigned=True,useLegacyImplementation=False)[:0])
