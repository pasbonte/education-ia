// Estime un temps de lecture en minutes à partir d'un texte brut.
// Heuristique : 200 mots/minute (lecture confortable en français),
// avec un plancher à 1 minute pour ne jamais afficher "0 min".
export function readingTime(text) {
	if (!text) return 1;
	const words = text.trim().split(/\s+/).length;
	return Math.max(1, Math.round(words / 200));
}
