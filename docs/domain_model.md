DB Relationships for V0.1:

Plays: A plater can play many positions.  A position can be played by many players. 
Performs: A player can have many statistical season records, each statistical season
record belongs to exatcly one player. 
Records: A team can have many statistical season records. Each statistical season record belongs to exatcly one team. 
Plays For: A player can belong to many teams throughout their career. A team can have many players throughout it's history. 
Signs: A player can sign many contracts throughout their career. Each contract belongs to exatcly one player. 
ContractOwnership: A team can hold many contracts. A contract can be held by different teams throughout it's lifetime. 
Contains: A contract can contain many contract years. Each contract year belongs to exatcly one contract. 