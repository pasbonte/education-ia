// Constantes globales du site, importables via `import { ... } from '../consts'`.
// Fichier conservé en .ts pour rester compatible avec le template Astro,
// mais le contenu est du JavaScript pur — pas besoin de toucher au typage.

export const SITE_TITLE = 'education-ia';
export const SITE_DESCRIPTION = "L'IA en éducation, vue d'un collège.";
export const SITE_URL = 'https://education-ia.1504.fr';
export const AUTHOR = 'education-ia.1504.fr';

// Catégories du blog. L'ordre ici détermine l'ordre d'affichage
// dans la page /categories. Le `slug` est utilisé comme segment
// d'URL : /categories/<slug>.
export const CATEGORIES = [
	{ slug: 'ia-education', label: "L'IA dans l'éducation" },
	{ slug: 'outils-ressources', label: 'Outils & ressources' },
	{ slug: 'reflexions', label: 'Réflexions' },
	{ slug: 'travaux-academies', label: "Travaux des académies sur l'IA" },
];

// Helpers dérivés (évite de les recalculer dans chaque page)
export const CATEGORY_SLUGS = CATEGORIES.map((c) => c.slug);

export const CATEGORY_BY_SLUG = Object.fromEntries(
	CATEGORIES.map((c) => [c.slug, c]),
);
