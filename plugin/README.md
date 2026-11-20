As discussed in https://github.com/en-wl/wordlist/discussions/429, I am now
using LLMs to help decide whether or not to add a word.  For full
transparency, here are the instructions and files that I use for that GPT at
https://chatgpt.com/g/g-6972895467f88191b57a7d071a15b5bf-scowl-word-evaluation

I originally created this for use in a project, then switched to creating a
GPT, and it is now a plugin.

I am constantly tweaking the instructions so these instructions may not
represent the exact ones I used for any single GitHub issue, but they should
provide similar results.

To make the plugin with ChatGPT just use `make plugin.zip` and then upload it
to your account.

You can then just give a list of words or a GitHub issue link and it will
create a report for you.  
