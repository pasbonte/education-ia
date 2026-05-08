import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const blog = defineCollection({
	// Charge les fichiers .md et .mdx dans src/content/blog/
	loader: glob({ base: './src/content/blog', pattern: '**/*.{md,mdx}' }),
	schema: ({ image }) =>
		z.object({
			title: z.string(),
			description: z.string(),
			pubDate: z.coerce.date(),
			updatedDate: z.coerce.date().optional(),
			heroImage: z.optional(image()),
			// Catégorie principale de l'article. La liste doit rester en sync
			// avec CATEGORIES dans src/consts.ts. Hardcodée ici car z.enum()
			// veut un tuple littéral (compatibilité TS strict éventuelle).
			category: z.enum(['ia-education', 'outils-ressources', 'reflexions', 'travaux-academies']),
			// Tags optionnels — pour usage futur (recherche, filtrage fin)
			tags: z.array(z.string()).optional(),
			// Résumé "En bref" affiché en encadré italique en tête d'article
			summary: z.array(z.string()).optional(),
			// Si true, l'article est mis en avant dans un bandeau "À la une"
			// sur la home (sous l'accroche, au-dessus de la grille). Ne pas
			// activer plus de 1 ou 2 articles à la fois pour rester lisible.
			featured: z.boolean().optional().default(false),
			// Nom de l'académie concernée (utile pour la catégorie
			// `travaux-academies`, où chaque article couvre une DRANE).
			// Affiché dans l'avertissement de tête sur la page catégorie.
			academie: z.string().optional(),
		}),
});

export const collections = { blog };
