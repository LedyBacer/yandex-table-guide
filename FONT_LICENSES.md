# Локальные шрифты

Локальные файлы используются только как fallback, если Google Fonts недоступен:

- `docs/assets/fonts/roboto-cyrillic-variable.woff2`;
- `docs/assets/fonts/roboto-latin-variable.woff2`;
- `docs/assets/fonts/roboto-mono-cyrillic-variable.woff2`;
- `docs/assets/fonts/roboto-mono-latin-variable.woff2`.

Источник зафиксирован для воспроизводимости:

- `@fontsource-variable/roboto@5.2.10`;
- `@fontsource-variable/roboto-mono@5.2.9`.

Оригинальные лицензии находятся в `docs/assets/fonts/LICENSE-roboto.txt` и
`docs/assets/fonts/LICENSE-roboto-mono.txt`.

CSS сначала запрашивает `Roboto` / `Roboto Mono` через Google Fonts. Локальные
семейства `Roboto Offline` / `Roboto Mono Offline` стоят следующими в
`--md-text-font` и `--md-code-font`, поэтому браузер выбирает их автоматически
при недоступности сети.
