# Criba Benchmark
Comparativa de rendimiento de la **Criba de Eratóstenes** implementada de manera funcionalmente equivalente en **Rust, C, Java y Python** (este último en dos variantes: nativo y con NumPy). Trabajo desarrollado en el marco de la materia *Teoría de Lenguajes de Programación* (UNSADA, 2026).
## Resultados

| Lenguaje         | Tiempo medio    | Factor relativo |
| ---------------- | --------------: | --------------: |
| Rust             |   737 ± 18 ms   |       **1.00x** |
| Python + NumPy   |   751 ± 25 ms   |        1.02x    |
| C                |   778 ± 66 ms   |        1.06x    |
| Java             |   849 ± 56 ms   |        1.15x    |
| Python (puro)    |  9712 ± 138 ms  |   **13.17x**    |

Mediciones con `hyperfine`: 3 warmups + 20 corridas. Resultado verificado: **5 761 455 primos** hasta `N = 10^8`.

Visualización gráfica: abrir `resultados/criba_chart.html` en el navegador.
## Estructura
```
.
├── criba/
│   ├── criba.c             # implementación en C
│   ├── criba.rs            # implementación en Rust
│   ├── Criba.java          # implementación en Java
│   ├── criba.py            # implementación en Python puro
│   └── criba_numpy.py      # implementación en Python + NumPy
└── resultados/
    ├── criba.md            # tabla generada por hyperfine
    ├── criba.json          # mismos datos en JSON
    └── criba_chart.html    # visualización del benchmark
```
## Cómo reproducirlo
### Pre-requisitos
WSL2 con Ubuntu o cualquier distribución Linux equivalente:
```bash
sudo apt update
sudo apt install -y build-essential default-jdk python3.12-venv hyperfine
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
source $HOME/.cargo/env
```
### Compilar
Desde `criba/`:
```bash
gcc -O3 -march=native -flto -o criba_c criba.c
rustc -C opt-level=3 -C target-cpu=native -C lto=fat -o criba_rust criba.rs
javac Criba.java
```
### Setup de Python con NumPy
Ubuntu 24 bloquea instalar paquetes con `pip` global por PEP 668. Hay que usar un venv:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy
```
### Ejecutar el benchmark
```bash
hyperfine --warmup 3 --runs 20 \
  --export-markdown ../resultados/criba.md \
  --export-json ../resultados/criba.json \
  './criba_c 100000000' \
  './criba_rust 100000000' \
  'java Criba 100000000' \
  'python3 criba_numpy.py 100000000' \
  'python3 criba.py 100000000'
```
Tiempo aproximado: 6 minutos.
### Verificación de correctitud
La criba hasta `N` debe devolver:
- `N = 10^7` → 664 579 primos.
- `N = 10^8` → 5 761 455 primos.
## Por qué estos resultados
El array de 100 MB no entra en la caché del CPU (L3 típica de 16-32 MB), así que el cuello de botella es el ancho de banda de RAM, no la velocidad del lenguaje. Por eso los compilados quedan empatados dentro del 6%. NumPy iguala a C/Rust porque paraleliza automáticamente vía BLAS (User: 1843 ms / Real: 751 ms ≈ 2.5 cores). Java paga ~15% por el arranque de la JVM. Python puro queda 13x atrás porque cada acceso al `bytearray` paga el overhead del intérprete.

La moraleja: **el rendimiento medido es el del programa, no el del lenguaje**.
## Hardware del experimento
- CPU: AMD Ryzen 7 5700 (8 cores físicos / 16 hilos, Zen 3).
- RAM: 8 GB asignada a WSL2 (sobre 16 GB físicos del host).
- SO: Windows 11 + WSL2 Ubuntu 24.04.
## Versiones de toolchain

| Herramienta | Versión |
| ----------- | ------- |
| GCC         | 13.3    |
| rustc       | 1.95.0  |
| OpenJDK     | 21.0.10 |
| CPython     | 3.12.3  |
| NumPy       | 2.4.4   |
| Hyperfine   | 1.18.0  |
