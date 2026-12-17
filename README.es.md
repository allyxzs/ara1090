<p align="center"><img src="assets/logo.svg" width="96" alt="ARA 1090 logo"></p>

# ARA 1090 · Monitor de Saneamiento

[English](README.md) · [Português](README.pt-BR.md) · **Español**

> Agua que llega, alcantarillado que sale, pérdidas a la vista.

![Demo](assets/demo.gif)

## Qué hace

Sigue indicadores y alertas de saneamiento barrio a barrio: cobertura de agua, cobertura de alcantarillado, pérdidas en distribución y un índice compuesto, con alertas por umbrales transparentes.

- Índice compuesto (agua 40% · alcantarillado 40% · pérdidas 20%)
- Paneles por barrio + tablero de alertas, filtro solo-alertas
- JSON entra, JSON sale — CLI y API local

![Screenshot](assets/print.png)

![Chart](assets/grafico.svg)

## Demo determinista

Datos ficticios y fijos (fecha de referencia 2026-12-17), totalmente sin conexión — misma salida en cada ejecución.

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

## Cómo ejecutarlo

```console
./bin/ara1090 serve          # http://127.0.0.1:10900
./bin/ara1090 demo           # deterministic offline demo (JSON)
./bin/ara1090 monitor exemplo/bairros.json
./bin/ara1090 grafico assets/grafico.svg
./bin/ara1090 --version
```

Luego abre http://127.0.0.1:10900 — interfaz en inglés, portugués y español (selector arriba, preferencia guardada; inglés por defecto).

## API local

| Route | Description |
|---|---|
| `GET /` | Trilingual interface (EN/PT/ES) |
| `GET /api/health` | `{"ok":true,"agente":"ara1090","porta":10900}` |
| `GET /api/demo` | Deterministic demo report (JSON) |
| `POST /api/monitor` | Same report for your JSON input |

## Pruebas

```console
make check
```

Las pruebas cubren el núcleo, los tres diccionarios de la interfaz (mismo conjunto de claves) y que los tres README existen y se enlazan.

## Privacidad

Corre solo en `127.0.0.1:10900`. Sin red externa, sin CDN, sin telemetría, cero dependencias (solo biblioteca estándar de Python). Tus datos nunca salen de la máquina.

## Límites honestos

Indicadores ilustrativos sobre datos que aportas — no es estadística oficial, análisis de calidad del agua ni reemplaza a la concesionaria/organismos públicos (SNIS/ANA en Brasil).

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
