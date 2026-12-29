# Les chiffres de Fratistique

L’application Fratistique lit [donnees.json](donnees.json) à chaque ouverture : budget de l’État et grandes entreprises. Les autres chiffres viennent directement d’Eurostat, de la Banque mondiale et de la BCE.

## Modifier un chiffre

1. Corriger `donnees.json`.
2. Avancer la date `miseAJour`. **Sans date plus récente, l’application garde son fichier actuel.** Deux corrections le même jour comptent donc pour une seule.
3. Vérifier que le contrôle automatique est vert. L’application ignore un fichier invalide et garde le précédent.

## Sources

- Budget : loi n° 2026-103 du 19 février 2026 de finances pour 2026, [Légifrance](https://www.legifrance.gouv.fr/jorf/article_jo/JORFARTI000053509625). Montants votés, pas montants exécutés.
- Valeur en Bourse : cours Euronext du 2 décembre 2026, relevés par XTB.
- Ventes et bénéfices 2025 : chiffres des groupes, relevés sur pea.fr. Ils restent à comparer aux rapports annuels.

Fratistique est indépendante de l’État et des entreprises citées.

Règles de confidentialité de l’application : [CONFIDENTIALITE.md](CONFIDENTIALITE.md).
