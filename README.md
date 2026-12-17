<p align="center"><img src="assets/logo.svg" width="96" alt="ARA 1090 logo"></p>

# ARA 1090 · Sanitation Monitor

**English** · [Português](README.pt-BR.md) · [Español](README.es.md)

> Water in, sewage out, losses in plain sight.

![Demo](assets/demo.gif)

## What it does

Tracks sanitation indicators and alerts neighborhood by neighborhood: water coverage, sewage coverage, distribution losses and a composite index, with alerts raised by transparent thresholds.

- Composite index (water 40% · sewage 40% · losses 20%)
- Neighborhood panels + alert board, alerts-only filter
- JSON in, JSON out — CLI and local API

![Screenshot](assets/print.png)

![Chart](assets/grafico.svg)

## Deterministic demo

Fictional, fixed data (reference date 2026-12-17), fully offline — same output every run.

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

## Run it

```console
./bin/ara1090 serve          # http://127.0.0.1:10900
./bin/ara1090 demo           # deterministic offline demo (JSON)
./bin/ara1090 monitor exemplo/bairros.json
./bin/ara1090 grafico assets/grafico.svg
./bin/ara1090 --version
```

Then open http://127.0.0.1:10900 — interface in English, Português and Español (selector in the header, preference saved; English by default).

## Local API

| Route | Description |
|---|---|
| `GET /` | Trilingual interface (EN/PT/ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1090","porta":10900}` |
| `GET /api/demo` | Deterministic demo report (JSON) |
| `POST /api/monitor` | Same report for your JSON input |

## Tests

```console
make check
```

Tests cover the core logic, the three interface dictionaries (identical key sets) and that the three READMEs exist and link to each other.

## Privacy

Runs only on `127.0.0.1:10900`. No external network, no CDN, no telemetry, zero dependencies (Python standard library only). Your data never leaves the machine.

## Honest limits

Illustrative indicators over data you supply — not official statistics, water-quality analysis or a substitute for the utility/public bodies (SNIS/ANA in Brazil).

## License

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
