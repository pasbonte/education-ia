# education-ia

Blog statique sur l'IA en éducation — par Pascal, principal de collège.

Site en prod : https://education-ia.1504.fr

## Stack

- [Astro](https://astro.build) (template `blog` officiel)
- JavaScript (pas de TypeScript à écrire)
- [Tailwind CSS v4](https://tailwindcss.com) avec couleur d'accent `#F97316`
- Polices : Lora (titres) + Inter (corps), via Google Fonts
- Markdown / MDX pour les articles
- Sitemap + RSS générés automatiquement
- Build local sur Mac → rsync vers `srv2` (HestiaCP, Ubuntu 24.04)

## Prérequis

- Node.js ≥ 22
- npm ≥ 10
- Pour le déploiement : alias SSH `srv2` configuré dans `~/.ssh/config`

## Commandes

```bash
npm install        # installer les dépendances
npm run dev        # lancer le dev server sur http://localhost:4321 (q+Enter pour stopper)
npm run build      # générer le site statique dans dist/
npm run preview    # prévisualiser le build dans dist/
./deploy.sh        # build + rsync vers srv2
./deploy.sh --dry-run   # simuler le déploiement (utile la 1re fois)
```

## Structure

```
src/
├── assets/         images du site (héros par article dans posts/)
├── components/     composants .astro (Header, Footer, ArticleCard, etc.)
├── content/blog/   articles Markdown (un fichier .md = un article)
├── layouts/        layouts (BlogPost.astro pour les articles)
├── lib/            helpers JS (reading-time.js)
├── pages/          routes du site
│   ├── about.astro
│   ├── blog/[...slug].astro    page d'un article
│   ├── categories/             pages des catégories
│   ├── index.astro             page d'accueil
│   └── rss.xml.js              flux RSS
├── styles/         CSS global (Tailwind + tokens)
├── consts.ts       SITE_TITLE, AUTHOR, CATEGORIES (à éditer ici)
└── content.config.ts   schema des articles
```

## Ajouter un nouvel article

1. **Créer le fichier Markdown** dans `src/content/blog/`. Le nom du fichier
   devient l'URL : `mon-article.md` → `/blog/mon-article/`. Préférer des slugs
   courts et en kebab-case.

2. **Ajouter une image héro** (recommandé) dans `src/assets/posts/` au format
   JPG ou PNG. Format conseillé : 1200×630, ratio 16/9.

3. **Frontmatter obligatoire** :

   ```markdown
   ---
   title: "Titre de l'article"
   description: "Phrase de 1-2 lignes qui apparaît sous le titre."
   pubDate: 'May 12 2026'
   heroImage: '../../assets/posts/mon-article.jpg'
   category: 'reflexions'
   ---

   Le contenu commence ici, en Markdown.
   ```

   Catégories possibles (slug) : `ia-education`, `outils-ressources`, `reflexions`.
   Pour modifier ou ajouter des catégories : édite `src/consts.ts`
   ET `src/content.config.ts` (ligne `z.enum([...])`).

4. **Tester en local** : `npm run dev` puis ouvrir http://localhost:4321/.
   L'article apparaît automatiquement sur la home (trié par date) et dans
   sa catégorie.

5. **Déployer** : `./deploy.sh`.

## Customiser

- **Titre / description du site, auteur, catégories** : `src/consts.ts`
- **Couleur d'accent** : `src/styles/global.css`, variables `--color-accent-*`
  dans le bloc `@theme`
- **Polices** : `src/styles/global.css` (variables `--font-display` /
  `--font-sans`) ET `<link>` Google Fonts dans `src/components/BaseHead.astro`
- **Page À propos** : `src/pages/about.astro`
- **Liens du footer** : `src/components/Footer.astro` (Mastodon, LinkedIn,
  Mentions — actuellement placeholders `#`)

## Déploiement

Le script `deploy.sh` exécute `npm run build` puis pousse `dist/` vers
le serveur via rsync :

```
rsync -avz --delete dist/ srv2:/home/user_education-ia/web/education-ia.1504.fr/public_html/
```

L'option `--delete` supprime côté serveur les fichiers qui ne sont plus
dans `dist/`. Donc **ne pas stocker** de fichiers à conserver dans
`public_html/` qui ne soient pas générés par le build (ex: pas de
`.htaccess` perso, pas de fichier de vérification SEO).

Première fois ? Lancer `./deploy.sh --dry-run` pour voir ce qui serait
fait sans rien envoyer.
