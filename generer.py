"""Génère les six pages de projet du portfolio dans le dossier projets/.

Usage : python generer.py
Le contenu de chaque page est dans la liste PROJETS ci-dessous. L'accueil
(index.html), le style (style.css) et le script (site.js) sont des fichiers à part.
"""
from pathlib import Path

ICI = Path(__file__).parent
SORTIE = ICI / "projets"

PLAY = '<span class="play" aria-hidden="true"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5z"/></svg></span>'


def img(fichier, alt, l, h, paresseux=True):
    lazy = ' loading="lazy"' if paresseux else ""
    return f'<img src="../img/{fichier}" alt="{alt}" width="{l}" height="{h}"{lazy}>'


def figure(fichier, alt, l, h, legende, large=False):
    cls = "figure wide" if large else "figure"
    return f'<figure class="{cls}">{img(fichier, alt, l, h)}<figcaption>{legende}</figcaption></figure>'


def liste(*points):
    return "<ul>\n" + "\n".join(f"            <li>{p}</li>" for p in points) + "\n          </ul>"


PROJETS = [
    {
        "slug": "miradei", "titre": "Miradei", "statut": "prod",
        "tag": "Plateforme web et application mobile · en ligne, version bêta",
        "description": "Miradei : plateforme web et application mobile qui réunissent la prière, les lectures du jour et l'histoire des miracles catholiques.",
        "lead": 'Prière, lectures du jour et histoire des miracles catholiques, sur le web et sur mobile. Gratuit, pour toujours.',
        "actions": [("Ouvrir miradei.com", "https://miradei.com", True)],
        "cover": img("miradei.jpg", "Page d'accueil de Miradei, avec son globe interactif", 1556, 753, False),
        "faits": [('354', 'miracles documentés'), ('2 600+', 'pages référencées dans le plan du site'), ('74', "écrans dans l'application"), ('3 langues', "dans l'application, hors connexion")],
        "corps": f"""
          <h2>Pourquoi</h2>
          <p>Les ressources catholiques en ligne sont dispersées. L'évangile du jour est sur un site, les horaires de messe sur un autre, et l'histoire des miracles dans des pages dont on ne connaît pas toujours la source. Miradei les rassemble. Le site est gratuit et le restera, sans publicité ni abonnement.</p>
          <p>Le contenu demande autant de soin que le code. Chaque fait sur un miracle ou un saint s'appuie sur plusieurs sources, et quand on n'est pas sûr, on ne publie pas.</p>

          <h2>Le site</h2>
          <p>Le site est en React. Le globe de la page d'accueil est fait avec Three.js, la carte des miracles et des pèlerinages avec CesiumJS, et les cartes des messes avec Leaflet. Derrière, un serveur Express et une base SQLite, avec un index plein texte pour chercher dans les textes du Magistère.</p>
          <p>Au début, le site était invisible pour les moteurs de recherche, comme beaucoup d'applications React. Plutôt que de tout réécrire, je prérends chaque page en HTML statique au moment de la construction. Le plan du site en compte aujourd'hui plus de 2 600.</p>

          <h2>L'application</h2>
          <div class="gallery phones">
            {img("miradei-app-1.jpg", "Écran d'accueil de l'application Miradei", 540, 960)}
            {img("miradei-app-2.jpg", "Écran du jour : évangile, confession, adoration", 540, 960)}
            {img("miradei-app-3.jpg", "Globe des miracles dans l'application", 540, 960)}
            {img("miradei-app-4.jpg", "Oratio, l'assistant de prière", 540, 960)}
          </div>
          <p>L'application est en React Native avec Expo. Elle doit fonctionner dans une église sans réseau, donc les textes sont embarqués et la Bible est gardée chapitre par chapitre dans une base locale. Elle existe en français, en anglais et en portugais. Les favoris et la progression se synchronisent avec le compte, et je peux mettre à jour le contenu sans publier une nouvelle version.</p>

          <h2>Oratio</h2>
          <p>Oratio est un assistant qui répond aux questions de foi. Un assistant de ce genre peut inventer ou se laisser détourner, alors je l'ai encadré. Il suit des consignes doctrinales strictes, un filtre relit chaque réponse, et une série de tests de détournement vérifie ces garde-fous. Des quotas par utilisateur et un plafond de dépense quotidien évitent les abus. Pour les réponses qui citent le Magistère, il s'appuie sur un service spécialisé.</p>

          <h2>Sécurité</h2>
          <p>Les mots de passe sont hachés avec bcrypt et la double authentification est disponible. Chaque session peut être révoquée, et l'utilisateur voit la liste des siennes. Le serveur refuse de démarrer s'il manque un secret de configuration. J'ai aussi mené un audit de sécurité interne, et je corrige ses constats au fil des versions.</p>

          <h2>Sources et licences</h2>
          <p>Le code est sous licence MIT et les textes rédigés sous Creative Commons BY-NC. La Bible est la traduction liturgique de l'AELF, citée comme il se doit, et les neuvaines viennent du domaine public. Si la licence d'un contenu change, il est retiré.</p>""",
        "role": "Développeur du site et de l'application. Responsable technique et sécurité depuis septembre 2026.",
        "technique": ['React', 'TypeScript', 'Three.js', 'CesiumJS', 'Leaflet', 'Express', 'SQLite', 'React Native', 'Expo', 'Nginx'],
    },
    {
        "slug": "herewejob", "titre": "Herewejob", "statut": "prod",
        "tag": "Agrégateur d'offres d'emploi · en ligne",
        "description": "Herewejob : un agrégateur qui réunit les offres de plus de quinze sites d'emploi dans une seule recherche.",
        "lead": "Toutes les offres d'emploi en une seule recherche. Au départ, un script pour ma propre recherche.",
        "actions": [("Ouvrir herewejob.fr", "https://herewejob.fr", True)],
        "cover": img("herewejob-accueil.jpg", "Page d'accueil de Herewejob, avec sa barre de recherche d'offres", 1600, 515, False),
        "faits": [('≈ 30 000', 'offres en ligne en décembre 2026'), ('13', 'sources collectées en continu'), ('247', "points d'entrée dans l'API"), ('9 critères', 'pour le score de compatibilité')],
        "corps": f"""
          <h2>Pourquoi</h2>
          <p>En février 2026, je cherchais un poste et je passais mes matinées à ouvrir les mêmes sites : France Travail, Indeed, Welcome to the Jungle, l'Apec. Une bonne partie des offres revenait d'un site à l'autre. J'ai d'abord écrit un script qui les rassemblait pour moi, sous le nom de JobRadar. Il est devenu Herewejob, un site ouvert à tous les métiers.</p>

          <h2>Ce qu'on y trouve</h2>
          <p>On cherche une offre par métier, lieu, contrat ou télétravail, ou directement sur une carte. Une fois connecté, on retrouve les offres classées selon son profil, ses candidatures dans un tableau à colonnes, et une alerte quand une nouvelle offre correspond. Il y a aussi des outils pour préparer sa candidature, de l'analyse du CV face à une offre jusqu'à la lettre de motivation.</p>
          <p>Les recruteurs peuvent consulter des profils anonymes. Ils voient les compétences, jamais le nom ni l'e-mail, tant que le candidat n'a pas accepté d'être contacté.</p>
          <div class="shots">
            {figure("herewejob-selection.jpg", "Offres sélectionnées avec leur score de compatibilité", 1272, 824, "Les offres sélectionnées pour le candidat, avec leur score de compatibilité.", True)}
            {figure("herewejob-kanban.jpg", "Tableau Kanban de suivi des candidatures", 1126, 708, "Le suivi des candidatures, de l'offre mise en favori à l'entretien.")}
            {figure("herewejob-alertes.jpg", "Liste des alertes reçues", 956, 886, "Les alertes sur les nouvelles offres compatibles.")}
            {figure("herewejob-ats.jpg", "Outil d'analyse de compatibilité ATS", 952, 840, "L'analyse de compatibilité entre un CV et une offre.")}
            {figure("herewejob-lettre.jpg", "Outil de rédaction de lettre de motivation", 926, 845, "La lettre de motivation rédigée à partir du CV et de l'offre.")}
          </div>

          <h2>Récupérer les offres</h2>
          <p>Chaque site demande sa propre méthode. France Travail a une API officielle, que j'interroge département par département. Pour Welcome to the Jungle, l'Apec ou Meteojob, j'utilise les API de recherche que leurs propres pages appellent. Les sites qui n'affichent leurs offres qu'en JavaScript passent par un navigateur automatisé, Playwright.</p>
          <p>Chaque collecteur tourne dans son propre processus, avec une limite de temps. Quand un site modifie sa page, ce qui arrive souvent, seul son collecteur tombe et les autres continuent.</p>

          <h2>Nettoyer les données</h2>
          <p>La collecte a été la partie facile. Le plus long a été de rendre les offres comparables entre elles. Les sites décrivent les secteurs avec plus de 500 libellés différents, que j'ai ramenés à une vingtaine. 183 000 offres d'agences d'intérim étaient classées en ressources humaines, parce que c'est le métier de l'agence et pas celui du poste. Une source annonçait comme mensuels des salaires qui étaient en fait annuels. Au-delà de 8 000 euros par mois, je considère maintenant qu'il s'agit d'un salaire annuel.</p>
          <p>Pour les doublons, je calcule deux empreintes. La première reconnaît une offre déjà vue sur la même source, pour la mettre à jour. La seconde porte sur le titre et l'entreprise, sans les mentions H/F, et repère la même offre publiée ailleurs. Quand il existe plusieurs copies, je garde la plus complète.</p>
          <p>Il faut aussi retirer les offres expirées. Vérifier une à une les 440 000 offres de France Travail aurait pris des jours. En comparant les identifiants en base avec ceux que renvoie l'API, environ 4 000 requêtes suffisent.</p>

          <h2>Le score de compatibilité</h2>
          <p>Le score compare l'offre au profil sur neuf critères, le poste comptant le plus. Je ne prends en compte que les critères que le candidat a renseignés, sinon un profil incomplet serait pénalisé. Au-delà de 80 %, le candidat reçoit une notification.</p>

          <h2>Sécurité</h2>
          <p>Le site garde des comptes et des CV, alors j'ai soigné l'authentification. Les mots de passe sont hachés avec bcrypt, la double authentification s'accompagne de codes de secours, et les jetons de connexion durent trente minutes et peuvent être révoqués. Plusieurs échecs verrouillent le compte, et une connexion depuis un nouvel appareil doit être confirmée par e-mail.</p>
          <p>Les descriptions d'offres viennent de sites que je ne contrôle pas. Elles sont donc nettoyées une première fois sur le serveur, puis une seconde fois dans le navigateur avant d'être affichées.</p>

          <h2>Côté technique</h2>
          <p>L'API est en FastAPI, asynchrone de bout en bout, devant une base PostgreSQL. L'interface est en React. Le tout tourne sur un serveur Linux derrière Nginx et Cloudflare, et chaque mise à jour est déployée par GitHub Actions puis contrôlée automatiquement. L'IA sert à lire les CV importés (Claude) et à rédiger les lettres (Llama, via Groq).</p>""",
        "role": "Créateur et développeur.",
        "technique": ['Python', 'FastAPI', 'PostgreSQL', 'SQLAlchemy', 'React', 'Playwright', 'Redis', 'Nginx', 'Cloudflare', 'GitHub Actions'],
    },
    {
        "slug": "cyber-cockpit", "titre": "Cyber Cockpit", "statut": "perso",
        "tag": "Outil local d'automatisation · usage personnel",
        "description": "Cyber Cockpit : un tableau de bord local qui collecte les offres d'emploi en cybersécurité, les trie et prépare les candidatures.",
        "lead": "Mon outil personnel de recherche d'emploi en cybersécurité. Il tourne sur mon ordinateur et prépare mes candidatures.",
        "actions": [("Demander une démonstration", "mailto:contact@afernandes-it.fr?subject=D%C3%A9monstration%20de%20Cyber%20Cockpit", False)],
        "cover": img("cockpit-offres.jpg", "Quatre offres d'emploi affichées dans Cyber Cockpit, avec leur source et leurs boutons d'action", 1368, 414, False),
        "faits": [('14 sites', 'collectés automatiquement, plus France Travail et LinkedIn'), ('15 cas', 'de référence pour tester le dédoublonnage'), ('12 s', 'pour générer un CV adapté à une offre'), ('100 % local', "aucune base distante, aucune clé d'API payante")],
        "corps": f"""
          <h2>Pourquoi</h2>
          <p>Herewejob couvre tous les métiers. Pour ma propre recherche en cybersécurité, je voulais quelque chose de plus précis, qui tourne sur mon ordinateur et qui m'aide aussi à préparer chaque candidature. Cyber Cockpit n'est pas en ligne et n'a qu'un utilisateur : moi.</p>

          <h2>Comment il fonctionne</h2>
          <p>Un petit serveur FastAPI se lance à l'ouverture de ma session et n'écoute que sur l'ordinateur. Toutes les trois à dix minutes selon le site, il interroge une quinzaine de sources : l'API de France Travail, les API de recherche de plusieurs sites d'emploi, et les pages carrières d'employeurs comme Sopra Steria ou Thales. Les offres arrivent dans une page web locale, triées par fraîcheur, et un son me prévient quand une nouvelle tombe. Une extension Chrome me permet d'y ajouter une offre vue ailleurs.</p>
          <p>Si un site change sa page ou me bloque, les autres continuent et un voyant m'indique la panne. Je ne contourne pas les protections anti-robots : un site qui en utilise n'est pas collecté automatiquement.</p>

          <h2>Les doublons</h2>
          <p>C'est la partie sur laquelle j'ai le plus travaillé. Une même offre peut apparaître sur cinq sites, avec un intitulé raccourci, le nom d'un cabinet à la place de celui de l'employeur, ou seulement un extrait du texte. J'ai préféré une règle de décision lisible à un score opaque. L'outil compare l'intitulé, l'employeur ramené à un nom canonique, le lieu, et le texte découpé en petits fragments de cinq mots. Certaines différences interdisent la fusion, par exemple deux lieux incompatibles. Une quinzaine de cas réels servent de test à chaque modification.</p>

          <h2>Préparer la candidature</h2>
          <p>Pour chaque offre, l'outil peut produire un CV adapté et une lettre en PDF. L'annonce est lue par Claude, qui en tire le salaire, l'expérience demandée ou le télétravail, sans rien inventer quand l'information manque. Pour le CV, le modèle ne réécrit pas mon parcours. Il propose un titre et un ordre de compétences, et une liste de garde-fous l'empêche d'ajouter un outil que je ne pratique pas.</p>
          <p>L'outil sait aussi remplir le formulaire de candidature dans le navigateur. Il s'arrête toujours avant l'envoi et n'a le droit ni de cocher des conditions, ni de saisir un mot de passe. C'est moi qui relis et qui envoie.</p>
          <div class="shots">
            {figure("cockpit-candidature.jpg", "Panneau Candidature auto de Cyber Cockpit", 1341, 219, "La candidature assistée, qui s'arrête avant le bouton d'envoi.", True)}
            {figure("cockpit-journal.jpg", "Journal de collecte de Cyber Cockpit", 1551, 966, "Le journal de collecte, avec pour chaque source le nombre d'offres lues et gardées.", True)}
          </div>

          <h2>Ce qui a demandé des corrections</h2>
          <p>J'ai retrouvé 89 offres qui disparaissaient du fil parce qu'elles avaient été republiées avec leur ancienne date. Des communes comme Courbevoie, écrites sans leur département, étaient jugées hors Île-de-France jusqu'à ce que j'ajoute la liste officielle des communes. Et la génération des documents était lente au début. Elle prend maintenant une douzaine de secondes pour un CV.</p>
          <p>Le projet représente près de 14 000 lignes de Python et une centaine de versions depuis octobre 2026.</p>""",
        "role": "Créateur et développeur.",
        "technique": ['Python', 'FastAPI', 'asyncio', 'JSON', 'Extension Chrome', 'python-docx', 'PyMuPDF', 'Claude'],
        "note": "Le code est privé. Je peux en faire une démonstration sur demande.",
    },
    {
        "slug": "kintana", "titre": "Kintana", "statut": "prod",
        "tag": "Expérience web · en ligne",
        "description": "Kintana : un ciel nocturne interactif avec un mode planétarium et de la musique d'ambiance, traduit en 45 langues.",
        "lead": 'Un ciel étoilé et de la musique calme dans un onglet. Et, pour les curieux, le vrai ciel.',
        "actions": [("Ouvrir kintana.dev", "https://kintana.dev", True)],
        "cover": img("kintana.jpg", "Kintana en mode planétarium : Orion, la Voie lactée, Jupiter et Mars", 1536, 753, False),
        "faits": [('108 071', 'étoiles réelles dans le catalogue'), ('20', 'constellations tracées'), ('45', "langues d'interface"), ('6', "pluies d'étoiles filantes, avec leur taux horaire")],
        "corps": f"""
          <h2>Pourquoi</h2>
          <p>Je voulais un onglet à laisser ouvert pour travailler ou faire une pause : un ciel étoilé et une musique calme, sans compte ni publicité. Le projet a ensuite grandi vers l'astronomie, et Kintana sait maintenant afficher le vrai ciel.</p>

          <h2>Deux façons de regarder le ciel</h2>
          <p>Le mode ambiance est un champ d'étoiles qu'on règle à son goût : densité, taille, couleur, scintillement, Voie lactée. Le mode planétarium montre le ciel réel selon le lieu, la date et l'heure, depuis onze sites d'observation comme le Cerro Paranal ou le pic du Midi, ou depuis chez soi. On peut accélérer le temps jusqu'à mille fois pour voir le ciel tourner.</p>
          {figure("kintana-2.jpg", "Le panneau de réglages de Kintana, ouvert sur le mode planétarium", 1568, 753, "Le mode planétarium et son panneau de réglages.")}

          <h2>Sous le capot</h2>
          <p>Le ciel est rendu avec Three.js et des shaders écrits à la main. Il contient 108 071 étoiles réelles, chacune avec sa position, sa magnitude et sa couleur, et 20 constellations tracées. Pour afficher autant d'étoiles sans ralentir, elles sont dessinées en une seule opération graphique, et la fréquence d'images se règle pour ménager la batterie d'un portable.</p>
          <p>J'ai ajouté quelques détails pour les amateurs d'astronomie. La pollution lumineuse suit l'échelle de Bortle, et six vraies pluies d'étoiles filantes sont disponibles, chacune avec son radiant et son taux horaire. L'interface est traduite en 45 langues.</p>""",
        "role": "Créateur et développeur.",
        "technique": ['React', 'Three.js', 'WebGL', 'GLSL'],
    },
    {
        "slug": "musikkk", "titre": "Musikkk", "statut": "perso",
        "tag": "Application de musique · projet personnel",
        "description": "Musikkk : un lecteur de musique sur iPhone et PC, dont les visuels réagissent au son en temps réel.",
        "lead": "Mon lecteur de musique personnel, avec des visuels qui suivent vraiment ce qu'on entend.",
        "actions": [("Voir la démo sur YouTube", "https://youtu.be/5OYI_NCLjMM", True)],
        "cover_html": f"""<div class="video" data-yt="5OYI_NCLjMM" data-titre="Démo vidéo de Musikkk">
      <a href="https://youtu.be/5OYI_NCLjMM" target="_blank" rel="noopener" aria-label="Voir la démo vidéo de Musikkk">
        {img("musikkk-app.jpg", "", 1600, 898, False)}
        {PLAY}
        <span class="label">Voir la démo en vidéo</span>
      </a>
    </div>""",
        "faits": [('41', 'scènes visuelles'), ('1 200+', "tests automatisés sur l'ensemble du projet"), ('471', 'versions en moins de quatre mois'), ('4 pistes', 'basse, batterie, voix, autres instruments')],
        "corps": f"""
          <h2>Pourquoi</h2>
          <p>Je voulais écouter ma musique avec des visuels qui suivent vraiment ce qu'on entend, pas un égaliseur qui saute en rythme. Aucune application ne le faisait comme je l'imaginais, alors je l'ai construite pour moi. La musique vient de mes propres achats.</p>
          <div class="gallery">
            {img("musikkk-2.jpg", "Scène de Musikkk : ondes colorées", 1280, 720)}
            {img("musikkk-3.jpg", "Scène de Musikkk : kaléidoscope", 1280, 720)}
            {img("musikkk-4.jpg", "Scène de Musikkk : barres de fréquences", 1280, 720)}
          </div>

          <h2>Sur iPhone</h2>
          <p>L'application est en React Native, avec un moteur audio natif écrit en Swift. Elle lit ma bibliothèque depuis mon propre serveur et en garde une copie locale pour fonctionner sans réseau.</p>
          <p>Pour les visuels, le serveur sépare chaque morceau en quatre pistes (batterie, basse, voix et le reste), puis mesure toutes les 20 millisecondes l'énergie, la brillance, les attaques ou la hauteur de chacune. Ce calcul prend plusieurs minutes par morceau, il tourne donc en arrière-plan. À la lecture, chaque instrument pilote une partie de l'image. La batterie fait pulser, la basse donne l'ampleur, la hauteur des notes oriente la couleur.</p>

          <h2>Sur PC</h2>
          <p>Sur PC, il n'y a pas de pistes préparées à l'avance. L'application capte le son de l'ordinateur, quelle que soit sa source, et l'analyse en direct. Elle découpe le son en bandes de fréquences, repère les attaques et estime le tempo. Elle est pensée pour un écran OLED en paysage, avec un noir absolu et des menus qui disparaissent au bout de quatre secondes. Le moteur graphique, écrit en WebGL2, est le même que sur iPhone, avec 41 scènes.</p>

          <h2>Ce qui a coincé</h2>
          <p>Mon premier moteur graphique plantait sur iPhone. Je suis passé à WebGL2 dans une vue web, ce qui m'a aussi permis de livrer de nouvelles scènes sans recompiler l'application. Sous Windows, la compilation du shader figeait l'écran près de 100 secondes avec Direct3D. En forçant OpenGL, on descend à une douzaine.</p>
          <p>Le projet compte plus de 1 200 tests. Pour les visuels, un outil compare au pixel près l'image avant et après chaque modification.</p>""",
        "role": "Créateur et développeur.",
        "technique": ['React Native', 'Expo', 'Swift', 'FastAPI', 'SQLite', 'WebGL2', 'TypeScript', 'Electron', 'Python'],
    },
    {
        "slug": "paroisse", "titre": "Paroisse Brunoy Val d'Yerres", "statut": "benevolat",
        "tag": "Bénévolat · informatique d'une paroisse",
        "description": "Informaticien bénévole du Secteur catholique Brunoy Val d'Yerres : reconstruction du site, règles de sécurité et documentation.",
        "lead": 'Le nouveau site du secteur, que le secrétariat met à jour lui-même.',
        "actions": [],
        "cover": img("paroisse.jpg", "Page d'accueil du nouveau site du secteur : horaires des messes et église Saint-Médard de Brunoy", 1060, 530, False),
        "faits": [('69', 'pages publiques, prérendues en HTML'), ('1 300+', 'tests automatisés'), ('974', 'feuilles paroissiales sauvées, de 1999 à 2026'), ('0', 'cookie et service tiers pour les visiteurs')],
        "corps": f"""
          <h2>Pourquoi</h2>
          <p>Je suis l'informaticien bénévole du Secteur catholique Brunoy Val d'Yerres, qui couvre cinq communes de l'Essonne. En septembre 2026, l'ancien site a dû être débranché. Les paroissiens, souvent âgés et sur téléphone, n'avaient plus d'endroit où trouver l'heure d'une messe ou le numéro d'un accueil. Il fallait un nouveau site, rapidement, que le secrétariat puisse ensuite tenir à jour sans moi.</p>

          <h2>Sauver l'ancien contenu</h2>
          <p>Avant de construire quoi que ce soit, j'ai récupéré ce qui pouvait l'être : les pages, plus de mille documents et 974 feuilles d'information paroissiale, de 1999 à 2026. Les pages manquantes sont venues de la Wayback Machine. Chaque page reprise garde sa source et la date à laquelle elle a été relevée, et un manque reste signalé plutôt que comblé au hasard. Une relecture de 50 pages contre leur source a encore trouvé treize erreurs, que j'ai corrigées.</p>

          <h2>Un site statique, et un petit serveur pour le secrétariat</h2>
          <p>Les visiteurs ne reçoivent que des pages HTML déjà prêtes, servies par Nginx. Il n'y a ni base de données ni code serveur sur leur chemin, donc presque rien à attaquer, et un affichage immédiat. Sur un téléphone, l'heure de la prochaine messe apparaît sans avoir à faire défiler la page.</p>
          <p>Le secrétariat, lui, se connecte à une petite administration. Il modifie le texte directement sur la page, ajoute des photos, dépose la feuille paroissiale de la semaine. Quand il publie, toutes les pages sont régénérées d'un coup. Si quelque chose échoue, rien ne change en ligne, et l'on peut revenir à l'une des 50 dernières versions.</p>

          <h2>Sécurité</h2>
          <p>Il n'y a qu'un compte d'administration. Le mot de passe est haché avec scrypt, la session tient dans un cookie protégé, et cinq échecs bloquent la connexion pendant quinze minutes. Sur le serveur, celui qui publie n'exécute jamais le code du dépôt, et le service tourne sous un compte sans shell. Une sauvegarde part chaque nuit à 3 h et reste trente jours. Les adresses IP des visiteurs sont tronquées avant d'être écrites dans le journal.</p>

          <h2>Où en est le projet</h2>
          <p>Le site est en cours de validation par le secrétariat, avant son ouverture sur le nom de domaine du secteur. J'ai écrit pour l'équipe un guide d'utilisation en français simple, ainsi que les procédures de mise à jour et de restauration.</p>""",
        "role": "Informaticien bénévole.",
        "technique": ['React', 'TypeScript', 'Express', 'SQLite', 'Nginx', 'systemd', 'ProseMirror', 'Vitest'],
        "note": "Photographie de l'église : Alexandre Fernandes.",
    },
]

GABARIT = """<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#130d08" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#FDF6EE" media="(prefers-color-scheme: light)">
<title>{titre} · Alexandre Fernandes</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="../style.css">
</head>
<body>

<nav class="topbar" aria-label="Navigation principale">
  <div class="wrap">
    <a class="logo" href="../index.html">Alexandre Fernandes <span>· Paris</span></a>
    <ul>
      <li><a href="../index.html#projets">Projets</a></li>
      <li><a href="../index.html#parcours">Parcours</a></li>
      <li><a href="../index.html#diplome">Diplôme</a></li>
      <li><a href="../index.html#contact">Contact</a></li>
    </ul>
  </div>
</nav>

<main>
  <header class="p-head">
    <div class="wrap">
      <a class="back" href="../index.html#projets"><span aria-hidden="true">←</span> Tous les projets</a>
      <p class="tag" data-s="{statut}">{tag}</p>
      <h1>{titre}</h1>
      <p class="lead">{lead}</p>{actions}
    </div>
  </header>

  <div class="wrap">
    {cover}
    <ul class="facts">
{faits}
    </ul>

    <div class="p-body">
      <article class="p-main">{corps}
      </article>
      <aside class="p-aside">
        <h2>Rôle</h2>
        <p>{role}</p>
        <h2>Technique</h2>
        <div class="chips">{technique}</div>{note}{bouton}
      </aside>
    </div>

    <div class="p-nav">
      <a href="{prec_slug}.html"><small><span aria-hidden="true">←</span> Projet précédent</small><b>{prec_titre}</b></a>
      <a class="next" href="{suiv_slug}.html"><small>Projet suivant <span aria-hidden="true">→</span></small><b>{suiv_titre}</b></a>
    </div>
  </div>
</main>

<footer>
  <div class="wrap">Alexandre Fernandes · Paris</div>
</footer>

<script src="../site.js" defer></script>
</body>
</html>
"""


def lien(libelle, href, principal):
    cls = "btn primary" if principal else "btn"
    cible = "" if href.startswith("mailto:") else ' target="_blank" rel="noopener"'
    return f'<a class="{cls}" href="{href}"{cible}>{libelle}</a>'


def generer():
    SORTIE.mkdir(exist_ok=True)
    n = len(PROJETS)
    for i, p in enumerate(PROJETS):
        prec, suiv = PROJETS[(i - 1) % n], PROJETS[(i + 1) % n]
        actions = ""
        if p["actions"]:
            actions = '\n      <div class="actions">' + "".join(lien(*a) for a in p["actions"]) + "</div>"
        cover = p.get("cover_html") or f'<div class="p-cover">{p["cover"]}</div>'
        faits = "\n".join(f"      <li><b>{b}</b><span>{s}</span></li>" for b, s in p["faits"])
        note = f'\n        <p class="note">{p["note"]}</p>' if p.get("note") else ""
        bouton = ""
        if p["actions"]:
            libelle, href, _ = p["actions"][0]
            bouton = "\n        " + lien(libelle, href, False)
        page = GABARIT.format(
            titre=p["titre"], description=p["description"], statut=p["statut"], tag=p["tag"], lead=p["lead"],
            actions=actions, cover=cover, faits=faits, corps=p["corps"], role=p["role"],
            technique="".join(f'<span class="chip">{t}</span>' for t in p["technique"]),
            note=note, bouton=bouton,
            prec_slug=prec["slug"], prec_titre=prec["titre"], suiv_slug=suiv["slug"], suiv_titre=suiv["titre"],
        )
        # espaces insécables de la typographie française autour des guillemets
        page = page.replace("« ", "«\u00a0").replace(" »", "\u00a0»")
        assert "—" not in page and "–" not in page, p["slug"]
        (SORTIE / f'{p["slug"]}.html').write_text(page, encoding="utf-8")
        print(f'projets/{p["slug"]}.html')


if __name__ == "__main__":
    generer()
