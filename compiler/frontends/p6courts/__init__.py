"""P6 courts pilot frontend: Cour de cassation (fr-cass), Hoge Raad (nl-hr), Naczelny Sad
Administracyjny (pl-nsa), Bundesverwaltungsgericht (de-bverwg). Each court is judged on its own.
The European Court of Human Rights copy is sealed and is never opened by this package."""
ADAPTER_VERSION = "p6courts-0.1"
COURTS = ("fr-cass", "nl-hr", "pl-nsa", "de-bverwg")
SEALED_NAMES = {"coe-ecthr"}
