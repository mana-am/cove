# Pythonistaからの移行

Coveには、Pythonistaと同じ名前と機能を持つモジュール（`clipboard`、`console`、`dialogs`、`notification`、`photos`、`location`、`motion`、`sound`、`speech`、`contacts`、`reminders`、`keychain`）が用意されています。多くのPythonistaスクリプトを、そのままCoveで実行できます。

これらのモジュールはCove SDK（`import cove`）の上に構築されているため、`import cove`が使える場所ならどこでも動作します。PythonistaではできてもCoveでは対応していない機能については、関数が`NotImplementedError`を送出し、代わりに何を使えばよいかを案内します。動くふりをすることはありません。

## 有効にする

Coveのターミナルで次のコマンドを一度実行します。

```sh
python3 -m cove.pythonista
```

これ以降、すべてのPythonスクリプトで`import console`や`import dialogs`などが使えるようになります。PythonistaのスクリプトをCoveのフォルダにコピーして実行してください。

このコマンドは、Pythonのパッケージフォルダに`cove_pythonista.pth`という小さなファイルを追加します。仮想環境を使っている場合は、その環境内で実行してください。モジュールを再び無効にするには、`python3 -m cove.pythonista --remove`を実行します。

単一のスクリプトだけで有効にしたい場合は、先頭に次の2行を書くだけでも同じことができます。

```python
import cove.pythonista
cove.pythonista.activate()
```

## 主な違い

- **本物のPython。** CoveのPythonはpipとターミナルを備えたCPythonです。Pythonistaのモジュールと並べて、あらゆるパッケージを利用できます。
- **`ui`とPythonistaの`scene`は非対応。** Pythonistaの`ui`モジュールとその`scene` APIはCoveにはありません。ダイアログには`dialogs`と`console`を使うか、[ui.showWebPage](reference/ui.md#ui.showWebPage)で独自のWebページを表示してください。`ui`や`scene`をインポートすると、短いヒント付きの`ImportError`が発生します。
- **キャンセルはPythonistaと同じ動作。** アラートのキャンセルボタン（`console.alert`、`input_alert`など）は`KeyboardInterrupt`を送出します。キャンセルされたダイアログ（`list_dialog`、`form_dialog`、`date_dialog`など）は`None`を返します。
- **画像はPIL画像。** 画像を返す関数は、Pillowが利用できる場合、Pythonistaと同様にPIL画像を返します（Cove PythonにはPillowが標準で含まれています。Pillowがない環境ではファイルのバイト列を返します）。
- **音声は一度に1つまで。** Coveのプレーヤーは1つだけです。新しい音声を再生すると、再生中の音声が置き換わります。
- **自作モジュールが優先。** Pythonは他のすべてを探したあと、最後にPythonistaの名前を探します。pipで同じ名前のパッケージ（例：`keyboard`や`sound`）をインストールした場合や、スクリプトの横に`sound.py`などのファイルを置いた場合は、そちらが優先されます。

## 各モジュールの対応状況

| Pythonista | Coveで動作するもの | 動作しないもの |
| --- | --- | --- |
| `clipboard` | `get`、`set`、`get_image`、`set_image` | 0より大きいインデックスを指定した`get_image(idx)` |
| `console` | `alert`、`input_alert`、`password_alert`、`login_alert`、`hud_alert`、`clear`、`quicklook`、`open_in`、`show_image`、`secure_input`、`set_idle_timer_disabled`、`write_link`。`set_color`、`set_font`、`hide_output`、`show_activity`、`hide_activity`は何もしません | `is_in_background` |
| `dialogs` | `list_dialog`、`form_dialog`、`text_dialog`、`edit_list_dialog`、`date_dialog`、`time_dialog`、`datetime_dialog`、`duration_dialog`、`share_text`、`share_url`、`share_image`、`pick_document`、および`console`のアラート | フォームフィールドの`tint_color`と`icon`（無視されます） |
| `notification` | 遅延指定の`schedule`、日時トリガー、繰り返し（毎時・毎日・毎週・毎月）、リンク、ボタン、画像1枚、`get_scheduled`、`cancel`、`cancel_all`、`remove_delivered`、`remove_all_delivered` | 位置情報トリガー、テキスト入力欄付きボタン、ボタンごとの異なるリンク、カスタムサウンド（デフォルト音が鳴ります） |
| `photos` | `pick_asset`、`pick_image`、`capture_image`、`save_image`、`get_assets`、`get_screenshots_album`、`get_recently_added_album`、`create_image_asset`、`get_image`、`Asset.get_image`、`get_image_data` | その他のアルバム、写真の編集・非表示・お気に入り・削除、`get_ui_image`、メタデータ。`get_assets`とアルバムは最新の100枚を保持します |
| `location` | `get_location`、`geocode`、`reverse_geocode`、`is_authorized`。`start_updates`と`stop_updates`も受け付けます | `render_map_snapshot` |
| `motion` | `get_gravity`、`get_user_acceleration`、`get_attitude`、`get_magnetic_field`。`start_updates`と`stop_updates`も受け付けます | 各読み取りに約0.1秒かかります |
| `sound` | 音声ファイルを指定した`play_effect`、`stop_effect`、`stop_all_effects`、`set_volume`、`Player`、長さ指定ありの`Recorder` | Pythonista内蔵サウンド（`'arcade:Coin_1'`）、`pitch`と`pan`（無視されます）、録音の途中停止、`Recorder.pause`、`meters`、`MIDIPlayer` |
| `speech` | `say`、`stop`、`is_speaking`、`recognize`、`get_synthesis_languages`、`get_recognition_languages` | |
| `contacts` | `get_all_people`、`find`、`get_person`、`add_person`、`remove_person`、`save`、`revert`、`get_all_groups`、`get_group`、`Group.get_members`。名前、組織、役職、電話番号、メール、Webアドレス、誕生日 | メモ、写真、住所の変更（読み取りは可能）、ふりがな、敬称・接尾辞、関連名、SNSプロフィール、グループの作成や変更 |
| `reminders` | `get_reminders`、`get_all_calendars`、`get_default_calendar`、`get_calendar`、`save()`付き`Reminder`、`delete_reminder`、日時指定の`Alarm` 1件 | リストの作成・名前変更・削除、位置情報アラーム、複数のアラーム |
| `keychain` | `get_password`、`set_password`、`delete_password`、`get_services`、`reset_keychain` | |
| `webbrowser` | `webbrowser.open(url)`でSafariを開きます | Pythonista内蔵ブラウザ |
| `ui`、`scene`、`objc_util`、`appex`、`editor`、`keyboard`、`canvas`、`cb` | | インポートすると代わりに何を使うべきか案内します |

## アラートとダイアログ

このPythonistaスクリプトはCoveでそのまま動作します。

```python
import console
import dialogs

name = console.input_alert("Your name?")
drink = dialogs.list_dialog("What do you drink?", ["Tea", "Coffee", "Water"])
if drink:
    console.hud_alert(f"Enjoy your {drink.lower()}, {name}!")
```

`input_alert`でキャンセルをタップすると`KeyboardInterrupt`が発生し、スクリプトが停止します。`list_dialog`を閉じると`None`が返ります。

Cove SDKで同じことを書くと次のようになります。こちらではキャンセルしてもスクリプトは停止しません。

```python
import cove

name = cove.ui.prompt(title="Your name?")
drinks = ["Tea", "Coffee", "Water"]
choice = cove.ui.pick_from_list(title="What do you drink?", items=drinks)
if name and choice is not None:
    cove.ui.toast(text=f"Enjoy your {drinks[choice].lower()}, {name}!", style="success")
```

`form_dialog`、`text_dialog`、`edit_list_dialog`はシート内に小さなWebページを表示します。完了ボタンを押すと値が返り、シートを閉じると`None`が返ります。

## 写真とカメラ

```python
import photos

image = photos.pick_image()
if image:
    image.thumbnail((800, 800))
    image.save("small.jpg")
    photos.save_image(image)
```

`photos.pick_asset()`と`photos.pick_image()`はシステムの写真ピッカーを使うため、アクセス許可は不要です。`get_assets()`と`get_screenshots_album()`は初回のみ写真ライブラリへのアクセス許可を求めます。これらのアセットは`~/Cove SDK/Photos`内のコピーであるため、読み取りはできますが、ライブラリ内の写真を編集したり削除したりはできません。

ライブラリ内の新しい写真はHEIC形式であることが多く、PillowはHEICを開けません。その場合、`Asset.get_image()`はその旨を通知します。`pick_image()`、`pick_asset()`、`capture_image()`から取得した画像はJPEGです。

## サウンドとスピーチ

```python
import sound
import speech
import time

speech.say("Recording for five seconds", "en-US")
while speech.is_speaking():
    time.sleep(0.1)
recorder = sound.Recorder("memo.m4a")
recorder.record(5)
recorder.wait()
print(speech.recognize("memo.m4a")[0][0])
sound.Player("memo.m4a").play()
```

Coveでは`Recorder.record()`に秒数の指定が必要で、指定した時間だけ録音が行われます。終了前に`stop()`を呼ぶと`NotImplementedError`が発生します。`recorder.wait()`はCove独自のメソッドで、ファイルが保存されるまで待機します。

`play_effect()`は、スクリプトの横に置いた`.wav`、`.mp3`、`.m4a`などの音声ファイルを再生します。Pythonista内蔵のサウンドはCoveには含まれていません。

## 通知

```python
import notification

notification.schedule("Time for a walk", delay=3600, title="Stand up", sound_name="default")
notification.schedule("Good morning", trigger={"hour": 8, "minute": 0, "repeats": True})
```

`pythonista3://Scripts/log.py?action=run&args=morning`のようなリンクは、タップするとCoveで`Scripts/log.py`を実行する通知になります。パスはCoveのフォルダを基準に解決されます。その他のリンクはそのまま開かれます。

## キーチェーン、連絡先、リマインダー

```python
import keychain
import reminders

keychain.set_password("weather", "me", "my-api-key")
print(keychain.get_password("weather", "me"))

r = reminders.Reminder()
r.title = "Buy milk"
r.save()
```

`keychain`モジュールは、スクリプトが[data.keychain.set](reference/data.md#data.keychain.set)で保存するパスワードと同じ場所にパスワードを保管します。`contacts`と`reminders`はPythonistaと同様に初回のみアクセス許可を求めます。Coveでは連絡先IDは数値ではなく文字列です。

## ターミナルからの個人データへのアクセス

ターミナル内のプログラムが初めてクリップボードやキーチェーンなどの個人データを読み取ろうとすると、Coveはターミナルのプログラムにそれを許可するかどうかを一度だけ確認します（[コンセプト](concepts.md)を参照）。

## Cove SDKへのステップアップ

Pythonistaのモジュールは、既存のスクリプトを手早く移植するのに便利です。新しいスクリプトでは、`cove`モジュールを使うことで、カレンダー、ウィジェット、ライブアクティビティ、ショートカット、オンデバイスモデル、天気、マップ、ヘルスケア、NFCなど、さらに多くの機能を利用できます。まずは[はじめに](getting-started.md)から始めるか、[リファレンス](reference/index.md)で任意のメソッドを探してみてください。
