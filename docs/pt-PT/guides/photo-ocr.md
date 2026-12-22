# Copiar o texto de uma fotografia

Com `media.photoPicker.pickSingle`, pode escolher uma fotografia, e `media.scan.text` lê o texto no dispositivo. Assim, um script de dez linhas transforma uma imagem de uma página, de uma placa ou de um recibo em texto que pode copiar.

## O que vai criar

Execute o script e escolha uma fotografia. O texto aparece na saída do script e é copiado para a área de transferência.

## O que precisa

- Cove no iPhone ou iPad, aberto no ecrã, pois o seletor de fotografias abre uma janela.
- O seletor do sistema partilha apenas a fotografia que escolher, sem pedir permissões. A leitura é feita no dispositivo, sem ligação à rede.

<a id="in-python"></a>

## O script em Python

Guarde-o como `Scripts/photo_text.py`.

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

- `pick_single` copia a fotografia para `~/Cove SDK/Photos` e devolve `{path, type, width, height, ...}`. Se cancelar, devolve `None`.
- `scan.text` devolve `{text, lines}`. Cada linha tem `text`, `confidence` (de 0 a 1) e `box`, que indica a posição na imagem em frações medidas a partir do canto superior esquerdo.
- As fotografias estão muitas vezes em formato HEIC. `scan.text` lê HEIC, JPEG e PNG.

<a id="in-node"></a>

## O script em Node

Guarde-o como `Scripts/photo-text.mjs`.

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

## Executar o script

Toque em Executar no editor do script ou escreva no terminal:

```sh
python3 Scripts/photo_text.py
```

Também pode usar o terminal para ler uma imagem que já esteja na pasta do Cove:

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Os caminhos são absolutos ou relativos à pasta do Cove (No meu iPhone › Cove na aplicação Ficheiros).

## Melhorar os resultados

- Se souber os idiomas, indique-os por ordem de preferência com `languages=["en-US", "zh-Hans"]`. Por predefinição, são detetados automaticamente.
- `level="fast"` é mais rápido para texto grande e nítido. O valor predefinido `accurate` é mais adequado para letras pequenas.
- Para manter apenas as linhas que o modelo reconheceu com confiança, use `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Outras formas de obter a imagem

- Para escolher várias fotografias de uma vez, use `cove.media.photo_picker.pick(limit=0)`. Devolve uma lista e 0 significa que não há limite.
- Para tirar uma fotografia, use `cove.media.camera.take_photo()`. Na primeira vez, pede acesso à câmara.
- Para digitalizar um documento, use `cove.media.scan.document()`. Abre o digitalizador do sistema, endireita cada página e devolve os caminhos das imagens pela ordem das páginas. Passe cada caminho a `scan.text`.
- Para obter a captura de ecrã mais recente, use `cove.media.photo_library.get_latest(limit=1)`. Devolve as fotografias e capturas de ecrã mais recentes sem abrir um seletor. Precisa de acesso a toda a fototeca, pelo que o sistema o pede na primeira vez.
- Para ler códigos QR e códigos de barras numa imagem, use `cove.media.scan.barcode_in_image(path=...)`.

## O que pode correr mal

- `needs-foreground` — O seletor precisa de ter o Cove aberto no ecrã. Num atalho em segundo plano, passe um ficheiro e chame apenas `scan.text`, que funciona sem janela.
- `invalid-input` — O caminho não aponta para um ficheiro. Os caminhos são absolutos ou relativos à pasta do Cove.
- `permission-denied` — Só se aplica à câmara, ao digitalizador ou a `photo_library.get_latest` quando o acesso está desativado. Ative-o em Definições › Aplicações › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Próximos passos

- Na pasta `cove-sdk` dos exemplos do Cove, encontra `photo_text.py`, pronto a executar. O ficheiro `camera_and_photos.py` tira uma fotografia, guarda uma imagem em Fotografias e encontra a captura de ecrã mais recente.
- Para resumir ou traduzir o texto, consulte [Resumir a área de transferência](summarize-clipboard.md) e [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Para guardar o resultado como lembrete, use [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Consulte todos os métodos de digitalização na [referência de media](../reference/media.md#media.scan.text).
