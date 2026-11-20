.DELETE_ON_ERROR:

plugin.zip: skills/scowl-word-evaluation/references/word_evaluation_guidelines.md
	rm -f plugin.zip && zip -r plugin.zip plugin.json skills

skills/scowl-word-evaluation/references/word_evaluation_guidelines.md: word_evaluation_guidelines.sh ../prompts/eval/*.md
	./"$<" > "$@"
