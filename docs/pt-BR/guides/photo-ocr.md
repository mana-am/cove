# Copie o texto de uma foto

`media.photoPicker.pickSingle` permite escolher uma foto e `media.scan.text` lê o texto nela no próprio dispositivo. Com um script de dez linhas, você transforma a imagem de uma página, placa ou recibo em texto que pode copiar.

## O que você vai criar

Ao rodar o script e escolher uma foto, o texto aparece na saída e é copiado para a área de transferência.

## O que você precisa

- Cove no iPhone ou no iPad, aberto na tela para exibir o seletor de fotos.
- O seletor do sistema só compartilha a foto escolhida, então dispensa permissões. A leitura acontece no dispositivo e funciona offline.

<a id="in-python"></a>

## O script em Python

Salve-o como `Scripts/photo_text.py`.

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

- `pick_single` copia a foto para `~/Cove SDK/Photos` e retorna `{path, type, width, height, ...}`. Se você cancelar, retorna `None`.
- `scan.text` retorna `{text, lines}`. Cada linha tem `text`, `confidence` (de 0 a 1) e `box`, que descreve sua posição na imagem em coordenadas fracionárias a partir do canto superior esquerdo.
- Muitas fotos vêm em HEIC. `scan.text` aceita HEIC, JPEG e PNG.

<a id="in-node"></a>

## O script em Node

Salve-o como `Scripts/photo-text.mjs`.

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

## Execute o script

Toque em Executar no editor do script ou digite este comando no terminal.

```sh
python3 Scripts/photo_text.py
```

Pelo terminal, também dá para usar uma imagem que já esteja na pasta do Cove.

```sh
cove call media.scan.text '{"path":"receipt.jpg"}' | jq -r .text
```

Os caminhos podem ser absolutos ou relativos à pasta do Cove (No Meu iPhone › Cove no app Arquivos).

## Como melhorar os resultados

- Se souber os idiomas do texto, informe-os em ordem de preferência, como em `languages=["en-US", "zh-Hans"]`. Por padrão, a detecção é automática.
- `level="fast"` é mais rápido para textos grandes e nítidos. O modo padrão, `accurate`, funciona melhor com letras pequenas.
- Para manter só as linhas que o modelo reconheceu com mais confiança, use `[l["text"] for l in result["lines"] if l["confidence"] > 0.5]`.

## Outras formas de obter a imagem

- Para selecionar várias fotos de uma vez, use `cove.media.photo_picker.pick(limit=0)`. O método retorna uma lista e 0 indica que não há limite.
- Para tirar uma foto, use `cove.media.camera.take_photo()`. Ele pede acesso à câmera na primeira vez.
- Para digitalizar um documento, use `cove.media.scan.document()`. O método abre o scanner de documentos do sistema, endireita cada página e retorna os caminhos das imagens na ordem das páginas. Passe cada caminho para `scan.text`.
- Para buscar a captura de tela mais recente, use `cove.media.photo_library.get_latest(limit=1)`. O método retorna as fotos e capturas de tela mais recentes sem abrir um seletor. Ele precisa de acesso a toda a fototeca, então o sistema pede permissão na primeira vez.
- Para ler códigos QR e códigos de barras de uma imagem, use `cove.media.scan.barcode_in_image(path=...)`.

## O que pode dar errado

- `needs-foreground`. O seletor precisa do Cove aberto na tela. Em um atalho em segundo plano, passe um arquivo e chame apenas `scan.text`, que funciona sem janela.
- `invalid-input`. O caminho não aponta para um arquivo. Use um caminho absoluto ou relativo à pasta do Cove.
- `permission-denied`. Pode ocorrer com a câmera, o scanner de documentos ou `photo_library.get_latest` quando o acesso está desativado. Ative-o em Ajustes › Apps › Cove.

```python
try:
    result = cove.media.scan.text(path="missing.jpg")
except cove.CoveError as e:
    print(e.code)  # invalid-input
```

## Próximos passos

- Experimente `photo_text.py` na pasta `cove-sdk` dos exemplos do Cove. Na mesma pasta, `camera_and_photos.py` tira uma foto, salva uma imagem no app Fotos e encontra a captura de tela mais recente.
- Resuma ou traduza o texto. Veja [Como resumir a área de transferência](summarize-clipboard.md) e [ai.translate.translate](../reference/ai.md#ai.translate.translate).
- Salve o resultado como lembrete com [pim.reminders.createReminder](../reference/pim.md#pim.reminders.createReminder).
- Consulte todos os métodos de digitalização na [referência de media](../reference/media.md#media.scan.text).
