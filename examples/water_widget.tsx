/** @jsxImportSource cove */
// A water widget written in JSX (TypeScript): run this once, then add the "Cove Script" widget and choose
// "cove-example-water". Its "+1 glass" button runs this same file without opening Cove. The count starts again
// every day. VStack, Text and the others make the same layout objects as widget_counter.py writes by hand.
// The comment on the first line tells TypeScript (and the editor) that the JSX here is a widget layout.
// Asks for no permission.
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { context, extension, VStack, HStack, Symbol, Text, Progress, Button } from 'cove';

const GOAL = 8;
const HERE = fileURLToPath(import.meta.url);
const STATE = HERE.replace(/\.tsx$/, '.json');
const today = new Date().toLocaleDateString('en-CA'); // YYYY-MM-DD in local time

let glasses = 0;
try {
  const saved = JSON.parse(readFileSync(STATE, 'utf8'));
  if (saved.day === today) glasses = saved.glasses;
} catch {}

const startedByButton = context.source === 'widget';
if (startedByButton) {
  glasses += 1;
  writeFileSync(STATE, JSON.stringify({ day: today, glasses }));
}

// A component of your own: a function that returns a layout node.
function Drops({ count }: { count: number }) {
  return (
    <HStack spacing={2}>
      {Array.from({ length: GOAL }, (_, i) => (
        <Symbol name={i < count ? 'drop.fill' : 'drop'} size={11} color="blue" />
      ))}
    </HStack>
  );
}

await extension.widget.set({
  id: 'cove-example-water',
  spec: {
    background: ['#E8F4FF', '#D0E8FF'],
    content: (
      <VStack alignment="leading" spacing={6}>
        <Drops count={glasses} />
        <Text size={18} weight="bold" design="rounded">{glasses} of {GOAL} glasses</Text>
        <Progress value={Math.min(glasses, GOAL)} total={GOAL} color="blue" />
        {glasses >= GOAL && <Text size={12} color="secondary">Done for today</Text>}
        <Button script={HERE} weight="semibold" color="blue">+1 glass</Button>
      </VStack>
    ),
  },
});

if (!startedByButton) {
  console.log(`The widget shows ${glasses} of ${GOAL} glasses.`);
  console.log('Touch and hold the Home Screen › Edit › Add Widget › Cove › "Cove Script", then');
  console.log('touch and hold the widget › Edit Widget and choose "cove-example-water".');
}
