<p align="center"><img src="assets/logo.svg" width="96" alt="ARA 1090 logo"></p>

# ARA 1090 · Monitor de Saneamento

[English](README.md) · **Português** · [Español](README.es.md)

> Água que chega, esgoto que sai, perdas à vista.

![Demo](assets/demo.gif)

## O que faz

Acompanha indicadores e alertas de saneamento bairro a bairro: cobertura de água, cobertura de esgoto, perdas na distribuição e um índice composto, com alertas por limiares transparentes.

- Índice composto (água 40% · esgoto 40% · perdas 20%)
- Painéis por bairro + quadro de alertas, filtro só-alertas
- JSON entra, JSON sai — CLI e API local

![Screenshot](assets/print.png)

![Chart](assets/grafico.svg)

## Demo determinística

Dados fictícios e fixos (data de referência 2026-12-17), totalmente offline — mesma saída em toda execução.

```console
$ ./bin/ara1090 demo
{
  "agent": "ara1090",
  "reference_date": "2026-12-17",
  "neighborhoods": [
    {
      "name": "Centro",
      "water": 99.2,
      "sewage": 96.5,
      "losses": 18.0,
      "alerts": [],
      "index": 94.68,
      "status": "good"
    },
    {
      "name": "Jardim Aurora",
      "water": 97.8,
      "sewage": 88.1,
      "losses": 24.5,
      "alerts": [],
      "index": 89.46,
      "status": "good"
    },
    {
      "name": "Vila Esperança",
      "water": 91.4,
      "sewage": 64.2,
```

## Como rodar

```console
./bin/ara1090 serve          # http://127.0.0.1:10900
./bin/ara1090 demo           # deterministic offline demo (JSON)
./bin/ara1090 monitor exemplo/bairros.json
./bin/ara1090 grafico assets/grafico.svg
./bin/ara1090 --version
```

Depois abra http://127.0.0.1:10900 — interface em inglês, português e espanhol (seletor no topo, preferência salva; inglês é o padrão).

## API local

| Route | Description |
|---|---|
| `GET /` | Trilingual interface (EN/PT/ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1090","porta":10900}` |
| `GET /api/demo` | Deterministic demo report (JSON) |
| `POST /api/monitor` | Same report for your JSON input |

## Testes

```console
make check
```

Os testes cobrem o núcleo, os três dicionários da interface (mesmo conjunto de chaves) e a existência/link dos três READMEs.

## Privacidade

Roda só em `127.0.0.1:10900`. Sem rede externa, sem CDN, sem telemetria, zero dependências (só biblioteca padrão de Python). Seus dados nunca saem da máquina.

## Limites honestos

Indicadores ilustrativos sobre dados que você fornece — não é estatística oficial, análise de qualidade da água nem substitui concessionária/órgãos públicos (SNIS/ANA no Brasil).

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
