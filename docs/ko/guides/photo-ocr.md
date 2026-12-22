# 사진에서 텍스트 복사하기

`media.photoPicker.pickSingle`로 사진을 선택하고 `media.scan.text`로 사진 속 글자를 기기에서 읽을 수 있습니다. 열 줄 정도의 스크립트로 문서, 표지판, 영수증 사진을 복사할 수 있는 텍스트로 바꿔 보세요.

## 만들 기능

스크립트를 실행하고 사진을 선택하면 사진 속 텍스트가 출력되고 클립보드에 복사됩니다.

## 준비물

- iPhone 또는 iPad에서 Cove를 화면에 열어 두세요. 사진 선택 창이 표시됩니다.
- 시스템 사진 선택 창은 선택한 사진만 공유하므로 권한이 필요 없습니다. 텍스트는 기기에서 읽으므로 네트워크 연결도 필요 없습니다.

<a id="in-python"></a>

## Python 스크립트

`Scripts/photo_text.py`로 저장하세요.

```python
import sys

import cove

photo = cove.media.photo_picker.pick_single(type="image")
if photo is None:
    sys.exit("No photo picked.")

result = cove.media.scan.text(path=photo["path"])
if not result["text"]:
    sys.exit("No text found in the photo.")

print(result["text"])
cove.copy(text=result["text"])
cove.ui.toast(text=f"Copied {len(result['lines'])} lines", style="success")
```

- `pick_single`은 사진을 `~/Cove SDK/Photos`에 복사하고 `{path, type, width, height, ...}`를 반환합니다. 취소하면 `None`을 반환합니다.
- `scan.text`는 `{text, lines}`를 반환합니다. 각 줄에는 `text`, 0부터 1까지의 신뢰도인 `confidence`, 이미지 왼쪽 위를 기준으로 위치를 비율로 나타낸 `box`가 있습니다.
- 사진은 흔히 HEIC 형식입니다. `scan.text`는 HEIC, JPEG, PNG를 모두 읽을 수 있습니다.

<a id="in-node"></a>

## Node 스크립트

`Scripts/photo-text.mjs`로 저장하세요.

```js
import { data, media, ui } from 'cove';

const photo = await media.photoPicker.pickSingle({ type: 'image' });
if (!photo) {
  console.error('No photo picked.');
  process.exit(1);
}

const result = await media.scan.text({ path: photo.path });
if (!result.text) {
  console.error('No text found in the photo.');
  process.exit(1);
}

console.log(result.text);
await data.clipboard.write({ text: result.text });
await ui.toast({ text: `Copied ${result.lines.length} lines`, style: 'success' });
```

## 실행하기

스크립트 편집기에서 ‘실행’을 탭하거나 터미널에 다음 명령을 입력하세요.

```sh
python3 Scripts/photo_text.py
```

Cove 폴더에 이미 있는 이미지도 터미널에서 처리할 수 있습니다.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

절대 경로나 Cove 폴더(파일 앱의 ‘나의 iPhone › Cove’)를 기준으로 하는 상대 경로를 사용하세요.

## 인식 결과 개선하기

- 사진 속 언어를 알고 있다면 `languages=["en-US", "zh-Hans"]`처럼 우선순위대로 지정하세요. 기본값은 자동 감지입니다.
- 크고 선명한 글자는 `level="fast"`로 더 빠르게 읽을 수 있습니다. 작은 글씨에는 기본값인 `accurate`가 더 적합합니다.
- 모델의 신뢰도가 높은 줄만 남기려면 `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`를 사용하세요.

## 이미지를 가져오는 다른 방법

- 여러 사진을 한 번에 선택하기 — `cove.media.photo_picker.pick(limit=0)`은 목록을 반환합니다. 0은 개수 제한이 없다는 뜻입니다.
- 새 사진 찍기 — `cove.media.camera.take_photo()`는 처음 실행할 때 카메라 접근 권한을 요청합니다.
- 문서 스캔하기 — `cove.media.scan.document()`는 시스템 문서 스캐너를 열고, 각 페이지의 기울기를 보정한 다음, 페이지 이미지 경로를 순서대로 반환합니다. 각 경로를 `scan.text`에 전달하세요.
- 최신 스크린샷 가져오기 — `cove.media.photo_library.get_latest(limit=1)`은 선택 창을 열지 않고 최신 사진이나 스크린샷을 가져옵니다. 전체 사진 보관함에 접근해야 하므로 처음에는 시스템이 권한을 요청합니다.
- QR 코드와 바코드 읽기 — `cove.media.scan.barcode_in_image(path=...)`로 이미지에 있는 코드를 읽을 수 있습니다.

## 발생할 수 있는 오류

- `needs-foreground` — 선택 창을 표시하려면 Cove가 화면에 열려 있어야 합니다. 백그라운드에서 실행되는 단축어에서는 파일을 전달하고 창이 필요 없는 `scan.text`만 호출하세요.
- `invalid-input` — 경로가 파일을 가리키지 않습니다. 절대 경로나 Cove 폴더 기준의 상대 경로를 사용하세요.
- `permission-denied` — 카메라, 문서 스캐너 또는 `photo_library.get_latest`의 접근 권한이 꺼져 있을 때만 발생합니다. 설정 › 앱 › Cove에서 권한을 켜세요.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## 다음 단계

- 바로 실행할 수 있는 버전 — Cove 예제의 `cove-sdk` 폴더에 있는 `photo_text.py`를 실행해 보세요. 같은 폴더의 `camera_and_photos.py`는 사진을 찍고, 이미지를 사진 앱에 저장하고, 최신 스크린샷을 찾습니다.
- 텍스트 요약 또는 번역 — [클립보드 내용 요약하기](summarize-clipboard.md)와 [ai.translate.translate](../reference/ai.md#ai.translate.translate)를 참고하세요.
- 결과를 미리 알림으로 저장하기 — [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder)를 참고하세요.
- 모든 스캔 메서드 — [미디어 레퍼런스](../reference/media.md#media.scan.text)에서 확인하세요.
