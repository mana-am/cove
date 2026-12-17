// Counts the words on the page and how long it takes to read.
//
// A page script without @match lines: it runs only when you pick it in Safari (page menu › Cove › word_count),
// and what it returns is shown there. It runs in the page and only uses what the browser offers.
const text = (window.getSelection().toString() || document.body.innerText).trim();
const words = text ? text.split(/\s+/).length : 0;
return { words, minutes: Math.max(1, Math.round(words / 230)), selection: window.getSelection().toString() !== '' };
