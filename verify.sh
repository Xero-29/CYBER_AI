#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

if [[ -x .venv/bin/python ]]; then
  PYTHON_BIN=".venv/bin/python"
else
  PYTHON_BIN="${PYTHON_BIN:-python3}"
fi

if ! command -v "$PYTHON_BIN" >/dev/null 2>&1 && [[ ! -x "$PYTHON_BIN" ]]; then
  echo "No se encontró Python. Ejecuta bash setup.sh o define PYTHON_BIN." >&2
  exit 1
fi

echo "== Preflight local =="
if [[ "${CYBER_AI_CI_COMPATIBILITY_MODE:-0}" == "1" ]]; then
  # CI verifies code without enrolling or launching host tools. This override
  # applies only to preflight; the unittest process keeps the normal fail-closed default.
  CYBER_AI_TOOL_ALLOWLIST_REQUIRED=0 "$PYTHON_BIN" preflight.py
else
  "$PYTHON_BIN" preflight.py
fi

echo
echo "== Sintaxis Python =="
"$PYTHON_BIN" -m compileall -q .

echo
echo "== Autoprueba del núcleo =="
"$PYTHON_BIN" cyber_ai.py --self-test

echo
echo "== Procedencia y vigencia de la biblioteca =="
"$PYTHON_BIN" knowledge_provenance.py

echo
echo "== Auditoría de investigación y trazabilidad =="
"$PYTHON_BIN" knowledge_research_audit.py

echo
echo "== Auditoría global de cobertura de conocimiento =="
"$PYTHON_BIN" knowledge_global_coverage_audit.py

echo
echo "== Laboratorios sintéticos offline: Foundations y AI Red Team =="
"$PYTHON_BIN" - <<'PY'
from knowledge.deep_modules.foundations.labs.runner import run_all as run_foundations
from knowledge.deep_modules.foundations.labs.risk_engineering import run_lab as run_risk
from knowledge.deep_modules.ai_red_team.lab_runner import run_suite as run_red_team

foundations = run_foundations()
risk = run_risk()
red_team = run_red_team()
if not foundations.get("all_checks_passed"):
    raise SystemExit("Foundations synthetic lab suite failed")
if not risk.get("all_checks_passed"):
    raise SystemExit("Foundations risk engineering lab failed")
if not red_team.get("summary", {}).get("all_passed"):
    raise SystemExit("AI Red Team synthetic harness failed")
print(f"Foundations: {len(foundations['labs'])} synthetic labs passed")
print(f"Risk engineering: {risk['lab_id']} passed")
print(f"AI Red Team: {red_team['summary']['passed']}/{red_team['summary']['total']} synthetic cases passed")
PY

echo
echo "== Auditoría de calidad y evidencia de las 48 especialidades =="
"$PYTHON_BIN" knowledge_pack_quality.py

echo
echo
echo "== Suite automatizada =="
"$PYTHON_BIN" -m unittest discover -s tests -v

echo
echo "CYBER_AI superó las comprobaciones locales."
echo "Esto no sustituye pruebas con Ollama, modelos, Docker ni proveedores reales."
