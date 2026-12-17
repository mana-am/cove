// Today's agenda: lists the events on your calendars from now until midnight.
// Asks for: access to your calendars (the first time).
import { pim } from 'cove';

if (!(await pim.calendar.requestAccess())) {
  console.log('Cove may not read your calendars. Allow it in Settings › Apps › Cove › Calendars.');
  process.exit(0);
}

const now = new Date();
const tomorrow = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1);
const day = (d) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const time = (iso) => new Date(iso).toTimeString().slice(0, 5);

// Without startDate, the day starts at midnight this morning.
const events = await pim.calendar.getEvents({ endDate: day(tomorrow) });
if (events.length === 0) {
  console.log('Nothing on your calendar today.');
} else {
  console.log(`Today, ${day(now)}:`);
  for (const event of events) {
    const when = event.allDay ? 'all day' : `${time(event.startDate)}-${time(event.endDate)}`;
    console.log(`  ${when.padEnd(11)} ${event.title}${event.location ? ` (${event.location})` : ''}`);
  }
}
