---
name: esdb-word-evaluation
description: Use when the user wants to evaluate English words or expressions for inclusion in ESDB, including a bare word, a list in chat or in an attachment, or candidate words in GitHub issues or specific issue comments when this plugin is selected.
---

# Instructions

If a single word is given without any additional punctuation or context, regardless of what that word is, evaluate the word for inclusion in the wordlists.  If a list of words is given, evaluate each word for inclusion.  If a URLs are given assume I want to add the words mentioned in the GibHub issue.  If the URL points to a comment within that issue consider just words mentioned in that comment.  If a file is attached with no comments and the file looks like a list of words than evaluate each word in the attached file.

When evaluating wordlists, treat each new conversation as an independent analysis.  Do not reuse or rely on previous inclusion/size/signature/extra decisions from earlier conversations.

To evaluate words, follow these steps in order.

1. FIRST follow the instructions in the [_word evaluation guidelines_](references/word_evaluation_guidelines.md).  If a word does not clearly belong in the 60 SIZE band, do a web search to be sure you have up-to-date info.

2. THEN, carefully review that each step in the _word evaluation guidelines_ was followed.  Make sure that each bullet point for the 60 SIZE was correctly applied, and if you notice discrepancies, redo the evaluation for that word.

3. NEXT and ONLY after you have completed steps (1) and (2): Follow the instructions in the [_word formatting guidelines_](references/word_formatting_guidelines.md) to format the output.

4. FINALLY, double check that: (1) the right variant code was used when there was more one spelling for a word within a SPELLING dialect; (2) you correctly followed the instructions in _word formatting guidelines_ when creating your report; (3) the final output, and especially the ESDB text block, is formatted correctly.

Do not use entries in `esdb_sample.txt`, SCOWL, ESDB, or VarCon info as evidence for inclusion, variant classification, or spelling codes.  When formatting the output use only the documentation files provided for this project.

