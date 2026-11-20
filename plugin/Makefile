.DELETE_ON_ERROR:

SKILL_FILES := \
  skills/esdb-word-evaluation/SKILL.md \
  skills/esdb-word-evaluation/references/*.txt \
  skills/esdb-word-evaluation/references/*.md


plugin.zip: plugin.json ${SKILL_FILES}
	rm -f plugin.zip && zip -r plugin.zip $^

skills/esdb-word-evaluation/references/word_evaluation_guidelines.md: word_evaluation_guidelines.sh ../prompts/eval/*.md
	./$< > $@


