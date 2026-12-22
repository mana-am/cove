// Plays a remote HLS (.m3u8) video with the native iOS AVPlayerViewController,
// supporting custom HTTP headers, playback speed, AirPlay and Picture-in-Picture.
// May ask for: Nothing.

import { media, ui } from 'cove';

const result = await media.video.play({
  url: 'https://devstreaming-cdn.apple.com/videos/streaming/examples/img_bipbop_adv_example_fmp4/master.m3u8',
  title: 'Apple HLS Sample',
  headers: {
    'User-Agent': 'CovePlayer/1.0',
  },
  autoplay: true,
  allowsPictureInPicture: true,
});

await ui.toast({
  text: result.completed ? 'Playback finished' : `Stopped at ${Math.round(result.position)}s`,
  style: 'info',
});
