# 📚 AI Course Summarizer

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)
![Contributions](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)

**Une application Python intelligente pour résumer vos cours automatiquement**

[Fonctionnalités](#-fonctionnalités) • [Installation](#-installation) • [Utilisation](#-utilisation) • [Documentation](#-documentation) • [Contribuer](#-contribuer)

</div>

---

## 🎯 À propos

**AI Course Summarizer** est une application Python qui utilise l'intelligence artificielle pour générer automatiquement des résumés de cours. Que ce soit une photo de tableau, des notes manuscrites ou du texte, notre outil transforme vos longues leçons en résumés concis et structurés.

### 💡 Valeur Ajoutée

Contrairement aux solutions comme ChatGPT ou Gemini qui imposent des **limitations d'utilisation** :
- ❌ ChatGPT : 40 messages/3 heures (version gratuite)
- ❌ Gemini : limitations similaires
- ✅ **Notre solution** : **Utilisation illimitée et gratuite** !

### 🌟 Pourquoi AI Course Summarizer ?

- 🚀 **Rapide** : résumé généré en quelques secondes
- 🆓 **Gratuit** : utilise le modèle Amazon Nova 2 Lite (gratuit)
- 🔄 **Flexible** : supporte images ET texte
- ♾️ **Sans limites** : aucune restriction de taux (rate limits)
- 🎓 **Spécialisé** : conçu pour les étudiants
- 🔒 **Autonome** : vos données restent sous votre contrôle

---

## ✨ Fonctionnalités

### Mode Image 📷
- ✅ Upload de photos de cours, tableaux, notes manuscrites
- ✅ Support de multiples formats : JPG, PNG, GIF, WebP
- ✅ Reconnaissance de texte via IA (OCR intelligent)
- ✅ Encodage automatique en base64

### Mode Texte 📝
- ✅ Saisie ou copier-coller de texte
- ✅ Support multi-lignes
- ✅ Traitement immédiat

### Résumés Intelligents 🧠
- ✅ Résumés en français simple (5-10 lignes)
- ✅ Organisation avec titres et puces
- ✅ Identification des concepts clés
- ✅ Signalement si texte peu lisible

---

## 📋 Pré-requis

- **Python** 3.7 ou supérieur
- **pip** (gestionnaire de paquets Python)
- Connexion Internet
- Compte gratuit sur [OpenRouter](https://openrouter.ai)

---

## 🚀 Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/Louay0007/ai-course-summarizer.git
cd ai-course-summarizer
```

### 2. Installer les dépendances

```bash
pip install requests
```

Ou avec un fichier requirements.txt :

```bash
pip install -r requirements.txt
```

### 3. Configurer la clé API

#### Option A : Configuration directe

Modifier le fichier `course_image_summarizer.py` :

```python
OPENROUTER_API_KEY = "sk-or-votre_cle_ici"
```

#### Option B : Variable d'environnement (recommandé)

**Linux/Mac :**
```bash
export OPENROUTER_API_KEY="sk-or-votre_cle_ici"
```

**Windows :**
```cmd
set OPENROUTER_API_KEY=sk-or-votre_cle_ici
```

### 4. Obtenir une clé API gratuite

1. Aller sur [https://openrouter.ai](https://openrouter.ai)
2. Créer un compte gratuit
3. Générer une clé API
4. Copier la clé (commence par `sk-or-...`)

---

## 💻 Utilisation

### Lancement du programme

```bash
python course_image_summarizer.py
```

### Menu principal

```
=== Résumé de cours avec une IA (OpenRouter) ===
Que veux-tu faire ?
1 - Résumer un cours à partir d'une IMAGE
2 - Résumer un cours à partir d'un TEXTE que tu écris

Tape 1 ou 2 et appuie sur Entrée :
```

### Mode 1 : Résumer une Image

```bash
Entre le chemin de ton image : photos/cours_maths.jpg

[... traitement ...]

=== Résumé généré par l'IA ===
Ce cours porte sur les dérivées en mathématiques.

Concepts principaux :
• La dérivée mesure la variation d'une fonction
• Formules de base : dérivée de x^n = n*x^(n-1)
• Applications en physique et économie
================================
```

### Mode 2 : Résumer du Texte

```bash
=== Saisie du texte du cours ===
Colle ou écris ton cours ci-dessous.
Quand tu as terminé, appuie sur Entrée sur une LIGNE VIDE.

La photosynthèse est le processus par lequel les plantes...
[ligne vide]

=== Résumé généré par l'IA ===
La photosynthèse : processus essentiel des plantes qui 
convertit la lumière en énergie chimique...
================================
```

---

## 🏗️ Architecture

### Structure du Projet

```
ai-course-summarizer/
│
├── course_image_summarizer.py   # Script principal
├── README.md                     # Documentation
├── requirements.txt              # Dépendances
├── LICENSE                       # Licence MIT
└── logo.jpg                      # Logo du projet
```

### Fonctions Principales

| Fonction | Description |
|----------|-------------|
| `lire_cle_api()` | Récupère la clé API |
| `demander_mode()` | Affiche le menu de sélection |
| `encoder_image_en_base64()` | Encode l'image en base64 |
| `deviner_type_image()` | Détecte le type MIME |
| `construire_contenu_message_pour_cours()` | Prépare le message (mode image) |
| `construire_contenu_message_pour_texte()` | Prépare le message (mode texte) |
| `appeler_openrouter()` | Appelle l'API OpenRouter |
| `extraire_resume_de_reponse()` | Extrait le résumé JSON |
| `main()` | Point d'entrée principal |

### Flux de Données

```mermaid
graph TD
    A[Démarrage] --> B{Mode?}
    B -->|Image| C[Encoder Image]
    B -->|Texte| D[Saisir Texte]
    C --> E[Construire Message]
    D --> E
    E --> F[Appel API OpenRouter]
    F --> G[Extraction Résumé]
    G --> H[Affichage]
```

---

## 🔧 Technologies Utilisées

- **Langage** : Python 3.x
- **API** : [OpenRouter](https://openrouter.ai) (interface unifiée pour LLMs)
- **Modèle IA** : Amazon Nova 2 Lite (gratuit)
- **Bibliothèques** :
  - `requests` : Communication HTTP
  - `base64` : Encodage d'images
  - `json` : Manipulation de données
  - `mimetypes` : Détection de types de fichiers

---

## 📊 Exemples de Cas d'Usage

### Pour Étudiants 🎓
- Révisions rapides avant examens
- Résumé de cours magistraux
- Synthèse de notes manuscrites

### Pour Professionnels 💼
- Résumé de présentations
- Synthèse de documents techniques
- Extraction de points clés

### Pour Chercheurs 🔬
- Résumé d'articles scientifiques
- Synthèse de diagrammes
- Analyse de schémas complexes

---

## ⚠️ Limitations

- ⚡ Nécessite une connexion Internet stable
- 📏 Images très grandes peuvent prendre plus de temps
- 🔍 Qualité du résumé dépend de la lisibilité de l'image
- 🌐 Résumés générés uniquement en français

---

## 🤝 Contribuer

Les contributions sont les bienvenues ! Voici comment vous pouvez aider :

### 1. Fork le projet
### 2. Créer une branche
```bash
git checkout -b feature/AmazingFeature
```

### 3. Commit vos changements
```bash
git commit -m 'Add some AmazingFeature'
```

### 4. Push vers la branche
```bash
git push origin feature/AmazingFeature
```

### 5. Ouvrir une Pull Request

### Idées de Contributions

- [ ] Interface graphique (GUI)
- [ ] Support d'autres langues
- [ ] Export en PDF/Markdown
- [ ] Traitement par lots (batch)
- [ ] Historique des résumés
- [ ] Mode hors-ligne avec cache
- [ ] Support de vidéos/audio

---

## 📜 Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

---

## 👨‍💻 Auteur

**Louay**

- GitHub: [@Louay0007](https://github.com/Louay0007)
- Email: louay.rjilii@gmail.com

---

## 🙏 Remerciements

- [OpenRouter](https://openrouter.ai) pour l'accès à l'API
- [Amazon Nova](https://aws.amazon.com/ai/generative-ai/nova/) pour le modèle gratuit
- Professeur **Radhi Yazidi** pour l'encadrement du projet

---

## 📞 Support

Si vous rencontrez des problèmes :

1. 📖 Consultez la [documentation](#-documentation)
2. 🐛 Ouvrez une [issue](https://github.com/votre-username/ai-course-summarizer/issues)
3. 💬 Rejoignez les [discussions](https://github.com/votre-username/ai-course-summarizer/discussions)

---

## 🗺️ Roadmap

- [x] Mode image
- [x] Mode texte
- [x] Support multi-formats
- [ ] Interface graphique (GUI)
- [ ] Export PDF
- [ ] Mode batch
- [ ] API REST
- [ ] Application web
- [ ] Application mobile

---

## ⭐ Montrer votre support

Si ce projet vous a aidé, donnez-lui une ⭐️ !

---

<div align="center">

**Made with ❤️ for students by students**

[⬆ Retour en haut](#-ai-course-summarizer)

</div>


