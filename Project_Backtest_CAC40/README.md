# Backtest momentum sur le CAC40
 
Le momentum est la tendance des actions qui ont bien monté récemment
à continuer de monter pendant un moment.
 
## Objectif
Ce backtest nous permettra d'abord de coder, pour la première fois,
un indicateur financier. Ensuite, de savoir si acheter les actions qui ont
le plus monté sur un an fait mieux que détenir toutes les actions dans un
portefeuille, frais inclus.
 
## Stratégie
La stratégie est simple : chaque mois, nous classons les titres selon leur
performance sur les 12 derniers mois (sans le dernier), puis nous gardons
les 10 premiers, à parts égales.
 
## Plan de travail
- [x] 27 déc. : données téléchargées
- [ ] 3 janv. : stratégie codée
- [ ] 10 janv. : frais et mesures
- [ ] 17 janv. : graphique et vérification des biais
- [ ] 23 janv. : README final
 
## Données et limites
Nos données proviennent de Yahoo Finance, via la bibliothèque yfinance.
Elles couvrent 2014 à fin 2025 : 2014 sert à calculer le premier signal,
et le backtest porte sur 2015-2025.
 
Nous avons exclu le titre URW (Unibail-Rodamco-Westfield), car son
historique sur Yahoo ne commence qu'en 2023.
 
Ces données sont non officielles et peuvent contenir des trous.
De plus, nous utilisons la composition de l'indice de décembre 2025 :
les entreprises sorties du CAC40 sont absentes, ce qui peut embellir
les résultats.
 