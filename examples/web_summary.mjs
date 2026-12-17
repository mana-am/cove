// Web page summary: loads a page out of sight, takes its title and text with a bit of
// JavaScript (web.evaluate), then summarizes it with Apple's on-device model when this
// device has it, and copies the summary. Needs the network. Asks for no permission.
// Another page: node web_summary.mjs https://example.com
import { ai, data, web, CoveError } from 'cove';

const url = process.argv[2] ?? 'https://en.wikipedia.org/wiki/Cove';

let page;
try {
  page = await web.evaluate({
    url,
    script: `return {
      title: document.title,
      text: [...document.querySelectorAll('p')].map((p) => p.innerText.trim()).filter(Boolean).join('\\n'),
    };`,
  });
} catch (error) {
  if (!(error instanceof CoveError) || !['native-error', 'timeout'].includes(error.code)) throw error;
  console.log(`Could not load ${url} (offline?): ${error.message}`);
  process.exit(0);
}
console.log(`Title: ${page.title}`);
console.log(`${page.text.length} characters of text`);

const status = await ai.local.getStatus();
if (!status.available) {
  // Older systems, devices without Apple Intelligence, or the model still downloading.
  console.log(`No summary: the on-device model is not available here. ${status.message}`);
  process.exit(0);
}
const summary = await ai.local.generate({
  prompt: page.text.slice(0, 8000),
  instructions: 'Summarize the text in two short sentences.',
  temperature: 0,
});
await data.clipboard.write({ text: summary });
console.log(`\nSummary (copied):\n${summary}`);
