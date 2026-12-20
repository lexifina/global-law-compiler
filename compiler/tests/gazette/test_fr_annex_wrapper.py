"""B1.3 (W3, 18 Dec): in JORF exports an annex opens with a bare '### Article' wrapper (no
denomination) before its printed caption. At 2e3dd66e that wrapper became a division heading inside
the annex and the annex body a provision (13 of 2,000 drawn FR documents). The wrapper must not split
the annex: no provision owns an annex caption. Fixture: the held text of JORF arrete-2015-04-23-546469
(journal-officiel/2015/05, france-law blob map 684da9c0), verbatim."""
from compiler.tests.gazette.test_adapter import bundle, rec, all_pass

JO = (
    "# Arrêté du 23 avril 2015 organisant l'exercice des attributions de l'ordonnateur principal du ministère de la défense\n"
    '\n'
    '- Nature : Arrete\n'
    '- Date du texte : 2015-04-23\n'
    '- Publication : 2015-05-05\n'
    '- JO n° : 0104\n'
    '- NOR : DEFF1510146A\n'
    '- Ministère : Ministère de la défense\n'
    '- Origine : JORF n°0104 du 5 mai 2015\n'
    '- Légifrance : https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000030546469\n'
    '\n'
    'Le ministre de la défense,\n'
    '\n'
    'Vu la loi organique n° 2001-692 du 1er août 2001 modifiée relative aux lois de finances ;\n'
    '\n'
    'Vu le code de la défense ;\n'
    '\n'
    'Vu le décret n° 2005-850 du 27 juillet 2005 modifié relatif aux délégations de signature des membres du Gouvernement ;\n'
    '\n'
    "Vu le décret n° 2009-1178 du 5 octobre 2009 modifié portant organisation de l'administration centrale du ministère de la défense ;\n"
    '\n'
    "Vu le décret n° 2009-1179 du 5 octobre 2009 modifié fixant les attributions et l'organisation du secrétariat général pour l'administration du ministère de la défense ;\n"
    '\n'
    'Vu le décret n° 2012-1246 du 7 novembre 2012 relatif à la gestion budgétaire et comptable publique ;\n'
    '\n'
    'Vu le décret n° 2014-1659 du 29 décembre 2014 portant répartition des crédits et découverts autorisés par la loi n° 2014-1654 du 29 décembre 2014 de finances pour 2015 ;\n'
    '\n'
    "Vu l'arrêté du 16 novembre 2005 modifié fixant les limites de certaines compétences confiées aux autorités appartenant à l'administration centrale du ministère de la défense ;\n"
    '\n'
    "Vu l'arrêté du 21 février 2012 modifié fixant la liste des gestionnaires de biens mobiliers affectés au ministère de la défense et des anciens combattants ;\n"
    '\n'
    "Vu l'arrêté du 18 février 2013 portant désignation du responsable de la fonction financière ministérielle du ministère de la défense ;\n"
    '\n'
    "Vu l'arrêté du 16 juillet 2013 relatif au Bulletin officiel des armées ;\n"
    '\n'
    "Vu l'arrêté du 6 février 2015 modifiant divers arrêtés relatifs aux règles de la comptabilité budgétaire, au cadre de la gestion budgétaire et au contrôle budgétaire de l'Etat,\n"
    '\n'
    'Arrête :\n'
    '\n'
    '## Article 1\n'
    '\n'
    'Les autorités mentionnées en annexe 1 sont chargées de la programmation des crédits et désignées responsables des programmes dont les crédits ont été mis à la disposition du ministre de la défense.\n'
    '\n'
    '## Article 2\n'
    '\n'
    'Les autorités désignées par les responsables de programme par décision publiée au Bulletin officiel des armées pour exercer les fonctions de responsable de budget opérationnel de programme sont chargées de la répartition et de la mise à disposition des crédits, dans la limite du périmètre budgétaire dont elles ont la responsabilité et des délégations qui leur sont consenties dans les conditions fixées par le décret du 27 juillet 2005 susvisé.\n'
    '\n'
    '## Article 3\n'
    '\n'
    "Les autorités désignées par les responsables de programme par décision publiée au Bulletin officiel des armées pour exercer les fonctions de responsable d'unité opérationnelle sont chargées de la prescription des besoins à satisfaire à partir des crédits mis à leur disposition, de leurs priorités et de leurs échéances, dans la limite du périmètre budgétaire dont elles ont la responsabilité et des délégations qui leur sont consenties dans les conditions fixées par le décret du 27 juillet 2005 susvisé.\n"
    '\n'
    '## Article 4\n'
    '\n'
    "Les directions et services mentionnés en annexe 2 sont chargés d'engager, de liquider et d'ordonnancer les recettes et les dépenses des programmes du ministère de la défense, dans la limite de leurs missions et des délégations qui leur sont consenties dans les conditions fixées par le décret du 27 juillet 2005 susvisé.\n"
    '\n'
    '## Article 5\n'
    '\n'
    "Sont chargées de l'exercice des compétences prévues à l'article 162 du décret du 7 novembre 2012 susvisé, dans la limite de leurs missions et des délégations qui leur sont consenties dans les conditions fixées par le décret du 27 juillet 2005 susvisé :\n"
    '\n'
    "1° Les autorités appartenant à l'administration centrale, mentionnées dans l'arrêté du 21 février 2012 susvisé, sans préjudice de leurs attributions en matière de gestion logistique des biens ;\n"
    '\n'
    "2° Les directions et services mentionnés à l'annexe 2 ;\n"
    '\n'
    '3° La direction des ressources humaines du ministère de la défense ;\n'
    '\n'
    '4° La direction des affaires juridiques.\n'
    '\n'
    '## Article 6\n'
    '\n'
    "La direction des affaires financières est chargée de la mise à jour de l'article 5 et de l'annexe 2 du présent arrêté.\n"
    '\n'
    '## Article 7\n'
    '\n'
    "La septième ligne du tableau de l'annexe 1 de l'arrêté du 16 novembre 2005 susvisé est remplacée par les dispositions suivantes :\n"
    '\n'
    "Actes d'ordonnateur définis par le décret n° 2012-1246 du 7 novembre 2012 relatif à la gestion budgétaire et comptable publique. |\n"
    '\n'
    "Les autorités et les responsables des directions et services désignés par l'arrêté du 23 avril 2015 organisant l'exercice des attributions de l'ordonnateur principal du ministère de la défense. |\n"
    '\n'
    "Pour les actes et dans les limites prévus par l'arrêté du 23 avril 2015 organisant l'exercice des attributions de l'ordonnateur principal du ministère de la défense. |\n"
    '\n'
    '## Article 8\n'
    '\n'
    "L'arrêté du 5 avril 2013 modifié portant désignation des responsables de programme du ministère de la défense est abrogé.\n"
    '\n'
    '## Article 9\n'
    '\n'
    'Le présent arrêté sera publié au Journal officiel de la République française.\n'
    '\n'
    '## Annexe\n'
    '\n'
    '### Article\n'
    '\n'
    'ANNEXES\n'
    '\n'
    'ANNEXE 1\n'
    '\n'
    'PROGRAMME, NUMÉRO ET INTITULÉ |\n'
    '\n'
    'AUTORITÉ RESPONSABLE |\n'
    '\n'
    'Mission « Défense » |\n'
    '\n'
    '144. Environnement et prospective de la politique de défense. |\n'
    '\n'
    'Directeur général des relations internationales et de la stratégie. |\n'
    '\n'
    '146. Equipement des forces. |\n'
    '\n'
    'Coresponsables :\n'
    '\n'
    "- chef d'état-major des armées ;\n"
    '\n'
    "- délégué général pour l'armement. |\n"
    '\n'
    '178. Préparation et emploi des forces. |\n'
    '\n'
    "Chef d'état-major des armées. |\n"
    '\n'
    '212. Soutien de la politique de défense. |\n'
    '\n'
    "Secrétaire général pour l'administration. |\n"
    '\n'
    'Mission « Anciens combattants, mémoire et liens avec la nation » |\n'
    '\n'
    '167. Liens entre la nation et son armée. |\n'
    '\n'
    "Secrétaire général pour l'administration. |\n"
    '\n'
    '169. Reconnaissance et réparation en faveur du monde combattant. |\n'
    '\n'
    "Secrétaire général pour l'administration. |\n"
    '\n'
    'Mission « Recherche et enseignement supérieur » |\n'
    '\n'
    '191. Recherche duale. |\n'
    '\n'
    "Délégué général pour l'armement. |\n"
    '\n'
    "Mission « Gestion et valorisation des ressources tirées de l'utilisation du spectre hertzien,des systèmes et des infrastructures de télécommunications de l'Etat » |\n"
    '\n'
    "762. Optimisation de l'usage du spectre hertzien et interception et traitement des émissions électromagnétiques. |\n"
    '\n'
    "Délégué général pour l'armement. |\n"
    '\n'
    '## Annexe\n'
    '\n'
    '### Article\n'
    '\n'
    'ANNEXE 2\n'
    '\n'
    'ORGANISME |\n'
    '\n'
    'PROGRAMME |\n'
    '\n'
    "Direction générale de l'armement |\n"
    '\n'
    'P. 144, P. 146, P. 178, P. 191, P. 212, P. 762 |\n'
    '\n'
    'Direction générale de la sécurité extérieure |\n'
    '\n'
    'P. 144, P. 146, P. 178, P. 212 |\n'
    '\n'
    'Direction de la protection et de la sécurité de la défense |\n'
    '\n'
    'P. 144, P. 178, P. 212 |\n'
    '\n'
    'Direction du renseignement militaire |\n'
    '\n'
    'P. 144, P. 178 |\n'
    '\n'
    "Direction interarmées des réseaux d'infrastructures et des systèmes d'information de la défense |\n"
    '\n'
    'P. 144, P. 146, P. 167, P. 178, P. 212, P. 762 |\n'
    '\n'
    'Direction centrale de la structure intégrée du maintien en condition opérationnelle des matériels terrestres |\n'
    '\n'
    'P. 144, P. 146, P. 178, P. 212, P. 762 |\n'
    '\n'
    'Direction centrale de la structure intégrée du maintien en condition opérationnelle des matériels aéronautiques |\n'
    '\n'
    'P.146, P.178, P.212, |\n'
    '\n'
    "Direction centrale du service industriel de l'aéronautique |\n"
    '\n'
    'P. 144, P. 902 |\n'
    '\n'
    'Direction des affaires financières |\n'
    '\n'
    'P. 144, P. 146, P. 167, P. 169, P. 178, P. 212, P. 762 |\n'
    '\n'
    'Direction du service national |\n'
    '\n'
    'P. 167, P. 212 |\n'
    '\n'
    "Service parisien de soutien de l'administration centrale |\n"
    '\n'
    'P. 144, P. 146, P. 167, P. 169, p. 178, P. 212 |\n'
    '\n'
    '---\n'
    '\n'
    'Fait le 23 avril 2015.\n'
    '\n'
    'Jean-Yves Le Drian\n'
    ''
).encode()


def _spans(n):
    return [(g[1], g[2]) for g in n["segments"]]


def test_bare_article_wrapper_keeps_annex_body():
    b, [(tid, st)] = bundle([(rec("546469", unit="2:fr-jo-r5", path="2015/05/arrete-2015-04-23-546469.md"), JO)])
    nodes = list(b.rows("node"))
    for cap in (b"ANNEXE 1",):
        at = JO.index(cap)
        own = [n["kind"] for n in nodes if n["kind"] != "instrument" and any(a <= at < z for a, z in _spans(n))]
        assert own and "provision" not in own, own
    for n in nodes:
        if n["kind"] == "provision":
            for a, z in _spans(n):
                assert b"\nANNEXE " not in JO[a:z], (a, z)
    all_pass(b)
