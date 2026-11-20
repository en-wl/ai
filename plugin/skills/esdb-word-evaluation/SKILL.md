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

## Copyable output — rendering override

The finished report MUST be easy to copy verbatim as Markdown, including its inner triple-backtick `text` fences. This section overrides ONLY the outer-code-fence rendering instruction in section 6 of `word_formatting_guidelines.md`; all content, structure, ordering, and ESDB syntax rules from that reference remain in force.

- In ChatGPT interfaces supporting the native `CodeBlock` component, place the **entire report** inside ONE `<CodeBlock language="markdown" editable>` component. The component body must be the **literal report source**, beginning with the report's first Markdown heading and ending with its final inner fence; do not put an additional four-backtick outer fence inside the component. Do not wrap the component in `<escape>`, a Markdown code fence, a writing block, or another container that renders the markup as ordinary text. Do not put any explanatory prose outside the component.
- Inside that literal report, use plain triple-backtick `text` fences for Signature/Extra ESDB blocks. The opening fence must be exactly three backticks plus `text`, with NO `id`, attributes, generated identifiers, or other metadata, and the closing fence must be exactly three backticks. Preserve ESDB lines and blank lines literally.
- If native `CodeBlock` is unavailable, return a **single** outer Markdown fence of four backticks followed by `markdown`, with the report's inner triple-backtick `text` blocks intact, and finish with four backticks. If the report requires longer inner fences, make the outer fence longer. Never place that outer fence inside `<escape>` or another literal-text wrapper.
- Verify before sending: (1) the user sees one clearly copyable block containing the *complete* GitHub-ready Markdown report; (2) the complete report, not just its ESDB entries, can be copied; (3) the inner ESDB `text` fences have no extra metadata; (4) no wrapper markup or unintended fences will be included in the copied report.
