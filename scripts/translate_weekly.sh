#!/usr/bin/env bash
# Run after abstract collection. Neither the model nor credentials are sent to Pages.
set -euo pipefail
feed=$1
count=$(python3 scripts/translate.py "$feed")
if [ "$count" = 0 ]; then
  echo "All available abstracts have Chinese text."
  exit 0
fi
echo "Translating $count new or revised abstracts"
work=$(mktemp -d)
cleanup() {
  if [ -n "${server:-}" ]; then kill "$server" 2>/dev/null || true; fi
  rm -rf -- "$work"
}
trap cleanup EXIT
fetch_verified() {
  curl --retry 3 --fail --silent --show-error --location --max-time 240 "$1" -o "$work/$2"
  echo "$3  $work/$2" | sha256sum --check
}
fetch_verified https://github.com/ggml-org/llama.cpp/releases/download/b13721/llama-b13721-bin-ubuntu-x64.tar.gz runtime.tar.gz c88b424a2f51751706c078811b5927c11c2d7d22b720678470d06caf86cad8ac
fetch_verified https://huggingface.co/tencent/Hy-MT2-1.8B-GGUF/resolve/6c541cd9ceb0f6ae60efb2c29fb597a498203db1/Hy-MT2-1.8B-Q6_K.gguf translator.gguf d98fe604dec1f28f58f80d7d560f7177e584d3b8e5835862687660e5ff97cb40
tar -xzf "$work/runtime.tar.gz" -C "$work" --strip-components=1
"$work/llama-server" -m "$work/translator.gguf" --host 127.0.0.1 --port 18983 --no-webui --offline \
    -np 8 -c 16384 --cache-ram 0 --jinja -t "$(nproc)" >"$work/server.log" 2>&1 &
server=$!
for attempt in {1..60}; do
  if curl -fs http://127.0.0.1:18983/health >/dev/null; then
    python3 -u scripts/translate.py "$feed" 18983 8 4200
    exit 0
  fi
  kill -0 "$server" 2>/dev/null || break
  sleep 1
done
tail -20 "$work/server.log"
exit 1
