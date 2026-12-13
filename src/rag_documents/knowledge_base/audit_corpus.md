# Audit des 15 PDF

| ID | Fichier | Analyse | Décision |
|---|---|---|---|
| S01 | Airflow_Simulation_Turbofan_Engine.pdf | CFD exploratoire; composants internes exclus | secondaire |
| S02 | Comment_fonctionne_un_turbofan_un.pdf | Vulgarisation, traduction et chiffres discutables | secondaire |
| S03 | EFFECTOFBY-PASSRATIOANDFANPRESSURERATIOONSEPARATE.pdf | Akyüz et Durmuş; résumé de cycle paramétrique | limité |
| S04 | Effects_of_air_to_fuel_ratio_on_parameters_of_combustor_used_for_gas_turbine.pdf | Aygun, Energy 305 (2024), 132346 | principal, section turbofan |
| S05 | energy_and_performance_analysis_turbofan.pdf | Cihangir, Aygun, Turan, Energy 260 (2022), 125085 | principal |
| S06 | etude_thermodynamique_turboreacteur_un.pdf | Lu et al., Energies 2019, 12, 1917; doi:10.3390/en12101917 | principal, architecture spécifique |
| S07 | fonctionnement_compresseur_turbofan_un.pdf | Suralimentation automobile | exclu |
| S08 | Lexique-fonctionnement-du-Turbo.pdf | Turbocompresseurs de moteurs à cylindres | exclu |
| S09 | refroidissement_turbines_gaz.pdf | Facchini et Innocenti, Techniques de l’Ingénieur BM4566 | principal, refroidissement générique |
| S10 | relation_composants_turboreacteur-10-28.pdf | NASA/TM—2005-213659, extrait pages imprimées 4–22, turbofan ITB | principal sous conditions |
| S11 | RobustMonitoringofTurbofanSensors_deux.pdf | Jérôme Lacaille, Robust Monitoring of Turbofan Sensors | principal, banc d’essai |
| S12 | tableau_sensors_un.pdf | Tableau image, provenance bibliographique absente | provisoire |
| S13 | thermodynamic_analysis_turbofan_engine_un.pdf | Yadav, Jugseniya, Pashilkar, ASME GT2005-68244 | principal, cycle au point de conception |
| S14 | Turbofan-Engine_un.pdf | Compilation pédagogique répétitive | secondaire |
| S15 | Turbofan-Engine-Technical-Specifications_un.pdf | Liste et tableau matériaux provenant notamment de StackExchange | non retenu |

## Conclusion
Bon socle pour thermodynamique stationnaire et architecture, insuffisant pour diagnostic causal multivarié. Deux sources hors domaine, répétitions dans la compilation, tableau capteurs image sans provenance, matériaux de faible autorité, CFD excluant les composants centraux, études de conception non assimilables à des trajectoires temporelles. Le rapport NASA porte sur un turbofan à combustion inter-turbines (ITB), pas un turbojet générique. Le papier Lu concerne une architecture ADTF proposée; ne pas transposer ses résultats spécifiques. L'étude Aygun sépare les types de moteurs : seule la section turbofan est retenue. Le refroidissement est générique avec exemples aéronautiques, non preuve du circuit C-MAPSS. Le résumé BPR est limité aux plages étudiées. Le corpus brut n'est pas suffisamment propre pour viser une performance fiable sans préparation.

## Sources annexes à acquérir (non utilisées comme preuves)
- NASA, Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation, DOI 10.1109/PHM.2008.4711414 (référence à vérifier).
- Documentation C-MAPSS correspondant exactement à la version du dataset.
- Articles de gas path analysis, component health parameters, fault signature matrices et modèles de régulation/transitoires.
