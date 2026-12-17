#!/bin/bash
# Shortcuts input and output: counts the words of the text a shortcut sends and returns the
# result to the shortcut. In Shortcuts, add Cove's "Run Shell Command" with the command
# `bash Examples/cove-sdk/shortcuts_io.sh` and some text as Input. Asks for no permission.

text=$(cove call shortcuts.getInput | jq -r '. // ""')
if [ -z "$text" ]; then
	echo "Not started from Shortcuts (or no input), so here is a sample text."
	text="Cove runs Python, Node and shell scripts on iPhone and iPad"
fi

words=$(wc -w <<<"$text" | tr -d ' ')
result=$(jq -cn --arg text "$text" --argjson words "$words" '{words: $words, characters: ($text | length), shout: ($text | ascii_upcase)}')

# setOutput answers true when Shortcuts started this run and gets the result.
if [ "$(cove call shortcuts.setOutput "$(jq -cn --argjson value "$result" '{value: $value}')")" = true ]; then
	echo "Returned to Shortcuts: $result"
else
	echo "Result (a shortcut would get it): $result"
fi
