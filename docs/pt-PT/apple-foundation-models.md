# O pacote de Python da Apple (apple_fm_sdk)

`apple_fm_sdk` é o pacote oficial de Python da Apple para o seu modelo no dispositivo, o modelo por trás da Apple Intelligence. Num Mac, instala-o com `pip install apple-fm-sdk`. O Cove é o único sítio onde corre no iPhone e no iPad. Vem integrado, por isso `import apple_fm_sdk` funciona sem instalar nada, e um script que escreveste num Mac corre no Cove sem alterações.

Usa o mesmo modelo que [`cove.ai.local`](reference/ai.md#ai.local.generate). Para uma pergunta rápida, `cove.ai.local.generate` é mais curto e funciona em Python, Node e no terminal. Usa `apple_fm_sdk` para conversas, respostas que vão aparecendo enquanto são escritas, ferramentas que o modelo pode chamar, respostas tipadas e código que partilhas com um Mac.

## O que precisas

- iOS 26 ou posterior, num iPhone ou iPad compatível com a Apple Intelligence.
- Apple Intelligence ativada em Definições › Apple Intelligence e Siri, e o modelo descarregado. A descarga começa quando a ativas.
- Um dispositivo real. O simulador não tem o modelo.
- `token_count` precisa do iOS 26.4 ou posterior.

Não é pedida qualquer permissão. Tudo corre no dispositivo, offline e gratuitamente.

O Cove tem dois Pythons e ambos têm o pacote. O teu código é igual nos dois:

- `python3` no terminal, e o botão Executar do editor, usam o Cove Python (CPython 3.14 dentro da app). Tem o próprio pacote da Apple, sem alterações.
- `python3-linux` é o Python do Debian no Linux do Cove. Tem a cópia do pacote do Cove, com os mesmos nomes, argumentos, resultados e erros. Algumas coisas diferem: vê [Diferenças em relação ao Mac](#differences-from-the-mac).

## Uma pergunta e uma resposta

```python
import asyncio
import apple_fm_sdk as fm


async def main():
    model = fm.SystemLanguageModel()
    available, reason = model.is_available()
    if not available:
        print("The on-device model is not available here:", reason)
        return

    session = fm.LanguageModelSession(instructions="Answer in one or two short sentences.")
    print(await session.respond("What is a haiku?"))


asyncio.run(main())
```

`respond`, `stream_response` e o `call` de uma ferramenta são `async`, tal como no pacote da Apple. Corre-os com `asyncio.run`.

Para mudar a forma como o modelo escreve, passa opções:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` escolhe um caso de uso (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ou barreiras de proteção mais permissivas (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Passa o modelo à sessão com `fm.LanguageModelSession(model=model)`.

## Mostrar a resposta enquanto é escrita

`stream_response` devolve a resposta enquanto o modelo a escreve. Cada valor é a resposta completa até ao momento, não apenas a parte nova:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

O streaming devolve apenas texto. Prime Ctrl+C para parar: o modelo também para na app.

## Respostas tipadas com @generable

Descreve a resposta como uma classe e o modelo preenche-a. `fm.guide` indica o que é cada campo e limita os seus valores:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` também aceita `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` e `regex`. Sem uma classe, passa `schema=` (um `fm.GenerationSchema`) ou `json_schema=` (um dict). Recebes então um `fm.GeneratedContent`; lê um campo com `content.value(str, for_property="name")`.

## Ferramentas que o modelo pode chamar

Uma ferramenta é uma função no teu script que o modelo chama enquanto responde, para coisas que não consegue saber:

```python
@fm.generable("Which city")
class CityArguments:
    city: str = fm.guide("The city's name")


class LocalTime(fm.Tool):
    name = "local_time"
    description = "The current time in a city"

    @property
    def arguments_schema(self) -> fm.GenerationSchema:
        return CityArguments.generation_schema()

    async def call(self, args: fm.GeneratedContent) -> str:
        city = args.value(str, for_property="city")
        times = {"tokyo": "21:30", "paris": "13:30"}
        return f"It is {times.get(city.lower(), '12:00')} in {city}."


session = fm.LanguageModelSession(tools=[LocalTime()])
print(await session.respond("What time is it in Tokyo right now?"))
```

Se `call` lançar uma exceção, o modelo recebe "Tool error: " e a mensagem, e continua.

## Uma conversa

Uma sessão lembra-se do que foi dito, para que a pergunta seguinte possa partir da anterior:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Uma sessão responde a um pedido de cada vez. Um segundo pedido espera até o primeiro terminar. Usa uma sessão por conversa.

## Guardar uma conversa e continuar mais tarde

`session.transcript` guarda toda a conversa. Guarda-a como JSON e inicia uma nova sessão a partir dela mais tarde:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Uma transcrição guardada num Mac também funciona, e vice-versa.

## O exemplo completo

O Cove traz isto como um script que podes correr: escolhe **Ficheiro › Abrir exemplos**, abre a pasta `cove-sdk` e depois `apple_foundation_models.py`. Faz uma pergunta, faz streaming de uma resposta, cria uma resposta tipada, chama uma ferramenta e guarda a conversa. Vê [Exemplos](examples.md).

## Diferenças em relação ao Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalação | Integrado | Integrado. `pip install apple-fm-sdk` diz que já está instalado | `pip install apple-fm-sdk`, que compila a biblioteca Swift da Apple |
| Imagens (`fm.ImageAttachment`) | Funcionam no iOS 27 | Lançam `fm.ImagePromptError` (também um `NotImplementedError`) que diz para usar `python3` | Funcionam no macOS 27 |
| `model.variant` | No iOS 27 | Sempre `None` | Como na documentação da Apple |
| `token_count` | iOS 26.4 ou posterior | iOS 26.4 ou posterior | Como na documentação da Apple |
| Tudo o resto | Funciona | Funciona | Funciona |

"Tudo o resto" significa: `SystemLanguageModel` com `is_available`, `context_size` e `token_count`; `LanguageModelSession` com `respond` (texto, `generating=`, `schema=`, `json_schema=`, `options=`) e `stream_response`; transcrições; ferramentas; `@fm.generable` e `fm.guide`; e todas as classes de erro. Algo que o Cove não consiga fazer lança um erro a dizê-lo. Nunca finge que funciona.

Em `python3-linux`, a app fecha uma sessão que ninguém tenha usado durante 10 minutos, e há no máximo 16 sessões abertas ao mesmo tempo. Importar a cópia do Cove fora do Cove lança `ImportError` e diz para fazer `pip install apple-fm-sdk` num Mac.

## Erros

Os erros são os da Apple, em ambos os Pythons. Todos eles são `fm.FoundationModelsError`; os erros enquanto o modelo responde são também `fm.GenerationError`:

```python
try:
    print(await session.respond("Summarize this chapter: ..."))
except fm.ExceededContextWindowSizeError:
    print("The conversation is too long. Start a new session.")
except fm.GuardrailViolationError:
    print("The model will not answer this.")
except fm.FoundationModelsError as error:
    print("The model failed:", error)
```

Os outros: `fm.AssetsUnavailableError`, `fm.RateLimitedError`, `fm.ConcurrentRequestsError`, `fm.RefusalError`, `fm.UnsupportedLanguageOrLocaleError`, `fm.UnsupportedGuideError`, `fm.DecodingFailureError` e `fm.InvalidGenerationSchemaError`.

Uma sessão comporta `model.context_size` tokens. `await model.token_count(prompt)` indica quantos tokens um prompt ocupa. Também conta `instructions=`, um schema, uma lista de ferramentas ou uma transcrição.

## A partir do Node e do terminal

`apple_fm_sdk` é apenas para Python. O Node e `cove call` obtêm as mesmas funcionalidades a partir dos métodos de sessão sobre os quais a cópia do Cove é construída: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) e [close](reference/ai.md#ai.local.session.close), com [ai.local.countTokens](reference/ai.md#ai.local.countTokens) para os tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) também devolve `contextSize`.

```js
import { ai } from 'cove';

const { id } = await ai.local.session.create({ instructions: 'Answer in one sentence.' });
const { requestId } = await ai.local.session.respond({ id, prompt: 'What is a haiku?' });
let event;
do {
  event = await ai.local.session.next({ id, requestId });
} while (event?.type !== 'done');
console.log(event.content);
await ai.local.session.close({ id });
```

Para uma pergunta única, [ai.local.generate](reference/ai.md#ai.local.generate) é mais simples.

## Quando algo corre mal

- **`is_available()` devolve `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: ativa a Apple Intelligence em Definições › Apple Intelligence e Siri. `MODEL_NOT_READY`: o modelo ainda está a ser descarregado; mantém o dispositivo ligado a Wi-Fi e à corrente, e tenta mais tarde. `DEVICE_NOT_ELIGIBLE`: este dispositivo não consegue correr o modelo, ou o iOS é anterior ao 26.
- **No simulador.** O simulador não tem o modelo. Usa um iPhone ou iPad real.
- **`token_count` falha.** Precisa do iOS 26.4 ou posterior. Atualiza o iOS.
- **`ImagePromptError` em `python3-linux`.** Corre o script com `python3`, que aceita imagens no iOS 27.
- **`ImportError` num Mac.** A cópia do Cove só funciona no Cove. Num Mac, corre `pip install apple-fm-sdk` para obteres o pacote da Apple.

Mais erros explicados de forma simples: [Quando algo corre mal](troubleshooting.md).
