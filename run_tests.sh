#!/bin/bash

rm -rf reports/*
mkdir -p reports

PROCESS_COUNT=${WORKERS:-auto}

echo "======================================================="
echo "▶ 테스트 시작 (병렬 프로세스: $PROCESS_COUNT)"
echo "======================================================="

echo "Running Main Tests..."
pytest -vv --disable-warnings \
  -n "$PROCESS_COUNT" \
  --ignore=tests/test_language.py \
  --html=reports/report-main.html \
  --self-contained-html \
  tests || true

echo "-------------------------------------------------------"

echo "Running Language Tests..."
pytest -vv --disable-warnings \
  --html=reports/report-lang.html \
  --self-contained-html \
  tests/test_language.py || true

echo "======================================================="
echo "▶ 테스트 완료. 리포트를 확인하세요."
echo "▶ 컨테이너가 꺼지지 않고 대기합니다..."

tail -f /dev/null