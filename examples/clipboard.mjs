// Clipboard: tidies the text you copied (extra spaces and blank lines) and copies it back.
// Run it with Cove open: reading the clipboard needs Cove on screen.
// Asks: iOS may ask "Allow Paste" when the text was copied in another app.
import { data, CoveError } from 'cove';

try {
  if (!(await data.clipboard.hasText())) {
    await data.clipboard.write({ text: 'Copy   some text,\n\n\n\nthen run   me again.' });
    console.log('The clipboard had no text, so I put a messy example there. Run me again.');
  } else {
    const text = await data.clipboard.read();
    const tidy = text
      .split('\n')
      .map((line) => line.replace(/\s+/g, ' ').trim())
      .join('\n')
      .replace(/\n{3,}/g, '\n\n')
      .trim();
    await data.clipboard.write({ text: tidy });
    const words = tidy.split(/\s+/).filter(Boolean).length;
    console.log(`Tidied ${text.length} characters into ${tidy.length} (${words} words) and copied them back.`);
  }
} catch (error) {
  if (!(error instanceof CoveError) || !['needs-foreground', 'capability-unavailable'].includes(error.code)) throw error;
  console.log(`Not available here (${error.code}): ${error.message}`);
}
