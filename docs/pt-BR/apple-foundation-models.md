# Pacote Python da Apple (apple_fm_sdk)

`apple_fm_sdk` é o pacote Python oficial da Apple para seu modelo no dispositivo, o modelo por trás da Apple Intelligence. No Mac, você o instala com `pip install apple-fm-sdk`. O Cove é o único lugar onde ele roda no iPhone e no iPad. Ele já vem integrado, então `import apple_fm_sdk` funciona sem precisar instalar nada, e um script que você escreveu no Mac roda no Cove sem alterações.

Ele usa o mesmo modelo que [`cove.ai.local`](reference/ai.md#ai.local.generate). Para uma pergunta rápida, `cove.ai.local.generate` é mais curto e funciona em Python, Node e no terminal. Use `apple_fm_sdk` para conversas, respostas que aparecem à medida que são escritas, ferramentas que o modelo pode chamar, respostas tipadas e código que você compartilha com um Mac.

## O que você precisa

- iOS 26 ou posterior, em um iPhone ou iPad compatível com a Apple Intelligence.
- Apple Intelligence ativada em Ajustes › Apple Intelligence e Siri, e o modelo baixado. O download começa quando você a ativa.
- Um dispositivo real. O simulador não tem o modelo.
- `token_count` requer iOS 26.4 ou posterior.

Nenhuma permissão é solicitada. Tudo roda no dispositivo, offline e gratuitamente.

O Cove tem dois Pythons, e ambos têm o pacote. Seu código é o mesmo nos dois:

- `python3` no terminal e o botão Executar do editor usam o Cove Python (CPython 3.14 dentro do app). Ele tem o próprio pacote da Apple, sem alterações.
- `python3-linux` é o Python do Debian no Linux do Cove. Ele tem a cópia do pacote do Cove, com os mesmos nomes, argumentos, resultados e erros. Algumas coisas diferem: veja [Diferenças em relação ao Mac](#differences-from-the-mac).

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

`respond`, `stream_response` e o `call` de uma ferramenta são `async`, como no pacote da Apple. Execute-os com `asyncio.run`.

Para mudar a forma como o modelo escreve, passe opções:

```python
options = fm.GenerationOptions(temperature=0.2, maximum_response_tokens=100)
print(await session.respond("Name a fruit.", options=options))

same_every_time = fm.GenerationOptions(sampling=fm.SamplingMode.greedy())
varied = fm.GenerationOptions(sampling=fm.SamplingMode.random(top=40, seed=1))
```

`fm.SystemLanguageModel(use_case=..., guardrails=...)` escolhe um caso de uso (`fm.SystemLanguageModelUseCase.CONTENT_TAGGING`) ou limites de proteção mais flexíveis (`fm.SystemLanguageModelGuardrails.PERMISSIVE_CONTENT_TRANSFORMATIONS`). Passe o modelo para a sessão com `fm.LanguageModelSession(model=model)`.

## Mostrar a resposta à medida que é escrita

`stream_response` entrega a resposta enquanto o modelo a escreve. Cada valor é a resposta inteira até o momento, não apenas a parte nova:

```python
shown = ""
async for text in session.stream_response("Write a haiku about the sea."):
    print(text[len(shown):], end="", flush=True)
    shown = text
print()
```

O streaming retorna apenas texto. Pressione Ctrl+C para parar: o modelo para no app também.

## Respostas tipadas com @generable

Descreva a resposta como uma classe e o modelo a preenche. `fm.guide` diz o que é cada campo e limita seus valores:

```python
@fm.generable("A cat up for adoption")
class Cat:
    name: str = fm.guide("A short, cute name")
    age: int = fm.guide("Age in years", range=(0, 20))
    profile: str = fm.guide("One sentence about its personality")


cat = await session.respond("Invent a cat at the shelter.", generating=Cat)
print(f"{cat.name}, {cat.age} years old: {cat.profile}")
```

`fm.guide` também aceita `anyOf`, `constant`, `count`, `element`, `max_items`, `maximum`, `min_items`, `minimum` e `regex`. Sem uma classe, passe `schema=` (um `fm.GenerationSchema`) ou `json_schema=` (um dict). Você então recebe um `fm.GeneratedContent`; leia um campo com `content.value(str, for_property="name")`.

## Ferramentas que o modelo pode chamar

Uma ferramenta é uma função no seu script que o modelo chama enquanto responde, para coisas que ele não tem como saber:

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

Se `call` levantar uma exceção, o modelo recebe "Tool error: " e a mensagem, e continua.

## Uma conversa

Uma sessão lembra o que foi dito, então a próxima pergunta pode continuar a partir da anterior:

```python
session = fm.LanguageModelSession(instructions="You are a friendly cooking helper.")
print(await session.respond("I have eggs, rice and spinach. What can I make?"))
print(await session.respond("How long does that take?"))
```

Uma sessão responde a uma solicitação por vez. Uma segunda solicitação aguarda até que a primeira termine. Use uma sessão por conversa.

## Salvar uma conversa e continuar depois

`session.transcript` guarda toda a conversa. Salve-a como JSON e inicie uma nova sessão a partir dela depois:

```python
import json

with open("chat.json", "w") as file:
    json.dump(await session.transcript.to_dict(), file)

with open("chat.json") as file:
    saved = await fm.Transcript.from_dict(json.load(file))
later = fm.LanguageModelSession.from_transcript(saved)
print(await later.respond("What did I have in the fridge?"))
```

Uma transcrição salva no Mac também funciona, e vice-versa.

## O exemplo completo

O Cove já vem com isso como um script pronto para executar: escolha **Arquivo › Abrir Exemplos**, abra a pasta `cove-sdk` e depois `apple_foundation_models.py`. Ele faz uma pergunta, transmite a resposta em streaming, cria uma resposta tipada, chama uma ferramenta e salva a conversa. Veja [Exemplos](examples.md).

## Diferenças em relação ao Mac

| | `python3` (Cove Python) | `python3-linux` | Mac |
| --- | --- | --- | --- |
| Instalação | Integrado | Integrado. `pip install apple-fm-sdk` informa que já está instalado | `pip install apple-fm-sdk`, que compila a biblioteca Swift da Apple |
| Imagens (`fm.ImageAttachment`) | Funciona no iOS 27 | Levanta `fm.ImagePromptError` (também um `NotImplementedError`) que instrui a usar `python3` | Funciona no macOS 27 |
| `model.variant` | No iOS 27 | Sempre `None` | Como na documentação da Apple |
| `token_count` | iOS 26.4 ou posterior | iOS 26.4 ou posterior | Como na documentação da Apple |
| Todo o resto | Funciona | Funciona | Funciona |

"Todo o resto" significa: `SystemLanguageModel` com `is_available`, `context_size` e `token_count`; `LanguageModelSession` com `respond` (texto, `generating=`, `schema=`, `json_schema=`, `options=`) e `stream_response`; transcrições; ferramentas; `@fm.generable` e `fm.guide`; e todas as classes de erro. Algo que o Cove não consegue fazer levanta um erro informando isso. Ele nunca finge funcionar.

No `python3-linux`, o app fecha uma sessão que ninguém usou por 10 minutos, e no máximo 16 sessões ficam abertas por vez. Importar a cópia do Cove fora do Cove levanta `ImportError` e instrui a executar `pip install apple-fm-sdk` em um Mac.

## Erros

Os erros são os da Apple, em ambos os Pythons. Todos eles são `fm.FoundationModelsError`; erros enquanto o modelo responde também são `fm.GenerationError`:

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

Uma sessão comporta `model.context_size` tokens. `await model.token_count(prompt)` informa quantos um prompt consome. Ele também conta `instructions=`, um schema, uma lista de ferramentas ou uma transcrição.

## No Node e no terminal

`apple_fm_sdk` é apenas para Python. Node e `cove call` obtêm os mesmos recursos a partir dos métodos de sessão nos quais a cópia do Cove se baseia: [ai.local.session.create](reference/ai.md#ai.local.session.create), [respond](reference/ai.md#ai.local.session.respond), [next](reference/ai.md#ai.local.session.next), [toolResult](reference/ai.md#ai.local.session.toolResult), [cancel](reference/ai.md#ai.local.session.cancel), [getTranscript](reference/ai.md#ai.local.session.getTranscript) e [close](reference/ai.md#ai.local.session.close), com [ai.local.countTokens](reference/ai.md#ai.local.countTokens) para tokens. [ai.local.getStatus](reference/ai.md#ai.local.getStatus) também retorna `contextSize`.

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

## Quando algo dá errado

- **`is_available()` retorna `(False, reason)`.** `APPLE_INTELLIGENCE_NOT_ENABLED`: ative a Apple Intelligence em Ajustes › Apple Intelligence e Siri. `MODEL_NOT_READY`: o modelo ainda está sendo baixado; mantenha o dispositivo no Wi-Fi e carregando, e tente novamente mais tarde. `DEVICE_NOT_ELIGIBLE`: este dispositivo não pode rodar o modelo, ou o iOS é anterior ao 26.
- **No simulador.** O simulador não tem o modelo. Use um iPhone ou iPad real.
- **`token_count` falha.** Requer iOS 26.4 ou posterior. Atualize o iOS.
- **`ImagePromptError` no `python3-linux`.** Execute o script com `python3`, que aceita imagens no iOS 27.
- **`ImportError` no Mac.** A cópia do Cove funciona apenas no Cove. No Mac, execute `pip install apple-fm-sdk` para obter o pacote da Apple.

Mais erros em linguagem simples: [Quando algo dá errado](troubleshooting.md).
