// Countdown: a 30-second Live Activity on the Lock Screen and in the Dynamic Island, and if
// you like, a timer that rings at the end like the Clock app's (AlarmKit, iOS 26).
// Asks for: permission to set alarms and timers (only if you choose the timer).
import { extension, pim, ui, CoveError } from 'cove';

const SECONDS = 30;
const sleep = (seconds) => new Promise((done) => setTimeout(done, seconds * 1000));

if (await pim.alarm.isAvailable()) {
  const choice = await ui.alert({
    title: 'Ring at the end?',
    message: 'Cove can set a timer that rings like the Clock app, even on silent.',
    actions: ['Set a timer', { title: 'No thanks', style: 'cancel' }],
  });
  if (choice === 0) {
    if (await pim.alarm.requestAuth()) {
      await pim.alarm.create({ duration: SECONDS, title: 'Cove countdown' });
      console.log(`A timer rings in ${SECONDS} seconds.`);
    } else {
      console.log('Cove may not set alarms. Allow it in Settings › Apps › Cove.');
    }
  }
}

let id;
try {
  id = await extension.liveActivity.start({
    title: 'Countdown',
    detail: 'from a Cove example',
    icon: 'timer',
    color: 'orange',
    progress: 0,
    endDate: new Date(Date.now() + SECONDS * 1000).toISOString(),
  });
} catch (error) {
  if (!(error instanceof CoveError) || !['capability-unavailable', 'permission-denied', 'needs-foreground'].includes(error.code)) throw error;
  console.log(`No Live Activity here (${error.code}): ${error.message}`);
  process.exit(0);
}

console.log('Lock the screen to see it. It counts down by itself; the bar moves every 5 seconds.');
for (let passed = 5; passed <= SECONDS; passed += 5) {
  await sleep(5);
  await extension.liveActivity.update({ id, progress: passed / SECONDS });
}
await extension.liveActivity.end({ id, detail: 'Time is up!' });
console.log('Time is up!');
