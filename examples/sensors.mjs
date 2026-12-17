// Sensors: one second of the accelerometer, today's steps, the compass heading and the
// Bluetooth devices nearby. A simulator has none of them; it says so and carries on.
// Asks for: Motion & Fitness (steps) and Bluetooth (the first time each).
import { device, CoveError } from 'cove';

// Runs one part; "not on this device" is a friendly line, not a crash.
async function step(name, part) {
  try {
    await part();
  } catch (error) {
    if (!(error instanceof CoveError) || !['capability-unavailable', 'needs-foreground', 'permission-denied'].includes(error.code)) throw error;
    console.log(`${name}: not available here (${error.code}): ${error.message}`);
  }
}

await step('Motion', async () => {
  if (!(await device.motion.isAvailable({ sensor: 'accelerometer' }))) return console.log('Motion: no motion sensor here.');
  const samples = await device.motion.read({ sensor: 'accelerometer', duration: 1, interval: 0.1 });
  const { x, y, z } = samples.at(-1);
  console.log(`Motion: ${samples.length} samples, last x ${x.toFixed(2)} y ${y.toFixed(2)} z ${z.toFixed(2)} g`);
});

await step('Steps', async () => {
  if (!(await device.motion.isAvailable({ sensor: 'pedometer' }))) return console.log('Steps: no step counter here.');
  const today = await device.motion.pedometer.query();
  console.log(`Steps: ${today.steps} today${today.distance ? `, ${(today.distance / 1000).toFixed(1)} km` : ''}`);
});

await step('Compass', async () => {
  if (!(await device.compass.isAvailable())) return console.log('Compass: no compass here.');
  const { magneticHeading } = await device.compass.getHeading();
  console.log(`Compass: the top of the device points ${Math.round(magneticHeading)}° from north`);
});

await step('Bluetooth', async () => {
  const state = await device.bluetooth.getState();
  if (state !== 'poweredOn' && state !== 'notDetermined') return console.log(`Bluetooth: ${state}, so no scan.`);
  const found = await device.bluetooth.scan({ duration: 5 });
  console.log(`Bluetooth: ${found.length} devices nearby`);
  for (const one of found.slice(0, 5)) console.log(`  ${one.name ?? '(no name)'} ${one.rssi} dBm`);
});
