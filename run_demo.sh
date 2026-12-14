#!/usr/bin/env bash
# Runs every program with sample inputs and saves the terminal output of
# each task to outputs/taskN.txt (used for the screenshots).
# The inputs are fed automatically, and each answer is printed right after
# its prompt, exactly as it would look when typed in the terminal.
#
# Usage: bash run_demo.sh        (to try a program yourself: python grade_checker.py)

set -u
cd "$(dirname "$0")" || exit 1
mkdir -p outputs
PROMPT="$(whoami)@$(hostname):~/$(basename "$PWD")\$"
OUT=""
# python3 on Linux/macOS, python on Windows (Git Bash)
if python3 --version >/dev/null 2>&1; then PY=python3; else PY=python; fi
export PYTHONIOENCODING=utf-8

task() { OUT="outputs/task$1.txt"; echo "===== Task $1: $2 =====" | tee "$OUT"; }
show() { echo "$PROMPT $*" | tee -a "$OUT"; eval "$@" 2>&1 | tee -a "$OUT"; }

# run a Python program, answering its input() prompts with the given values
run_py() {
  local prog="$1"; shift
  echo "$PROMPT $PY $prog" | tee -a "$OUT"
  $PY - "$prog" "$@" <<'PY' 2>&1 | tee -a "$OUT"
import sys, builtins, runpy
prog, answers = sys.argv[1], iter(sys.argv[2:])
def typed_input(prompt=""):
    value = next(answers)
    print(prompt + value)
    return value
builtins.input = typed_input
sys.argv = [prog]
runpy.run_path(prog, run_name="__main__")
PY
}

task 1 "Grade Checker"
for s in 95 85 72 64 45 abc; do run_py grade_checker.py "$s"; done

task 2 "Student Grades"
run_py student_grades.py \
  3 \
  1 Rahul A \
  2 Aman A \
  2 Zoya \
  1 priya \
  5 \
  3 \
  4

task 3 "Write to a File"
rm -f sample.txt
show 'ls sample.txt'
run_py write_file.py
show 'ls -l sample.txt'

task 4 "Read from a File"
run_py read_file.py
