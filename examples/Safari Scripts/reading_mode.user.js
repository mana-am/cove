// ==UserScript==
// @name        Reading mode
// @description Easier-to-read Wikipedia articles
// @match       *://*.wikipedia.org/wiki/*
// @exclude     *://*.wikipedia.org/wiki/Special:*
// @run-at      document-end
// ==/UserScript==
//
// A page script: Cove's Safari extension runs it by itself on the pages its @match lines name. Move this
// "Safari Scripts" folder to the top of Cove's folder, turn Cove on in Settings › Apps › Safari › Extensions,
// allow it on wikipedia.org, and open an article. It only uses what the browser offers; its button hands the
// page to a Cove script (page_to_markdown.py) with cove.run(), which opens Cove.

const style = document.createElement('style');
style.textContent = `
  #mw-content-text { font-size: 1.08em; line-height: 1.7; max-width: 42em; }
  #mw-content-text p { margin-bottom: 0.9em; }
  .cove-note { position: fixed; right: 12px; bottom: 16px; z-index: 2147483647; display: flex; gap: 10px;
    align-items: center; padding: 8px 12px; border-radius: 12px; background: rgba(28, 28, 30, .88); color: #fff;
    font: 13px -apple-system, sans-serif; }
  .cove-note button { font: inherit; color: #fff; background: #0a84ff; border: 0; border-radius: 8px; padding: 4px 10px; }
`;
document.head.append(style);

const note = document.createElement('div');
note.className = 'cove-note';
note.textContent = 'Reading mode by Cove';
const save = document.createElement('button');
save.textContent = 'Save';
// cove.run(script, input): the page (link, title, selection, text, HTML) and input go to a Cove script in the
// "Safari Scripts" folder, which reads them with extension.safari.getInput().
save.addEventListener('click', () => cove.run('page_to_markdown.py', { from: 'reading mode' }));
note.append(save);
document.body.append(note);
