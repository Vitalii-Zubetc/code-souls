#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Точка входа Code Souls.

Реализация (v4, монолитный RPGTutorV4) расслоена на пакет code_souls/:
  code_souls/engine/   — игровые правила (state, history, xp, boss, location)
  code_souls/narrator/ — LLM: промпты, вызовы моделей, контекст, роутинг
  code_souls/game.py   — RPGGame, оркестрация Engine + Narrator
  code_souls/cli.py    — CLI-цикл

Подробности решения — ARCHITECTURE.md, DEVLOG.md (2026-07-24).
"""

from code_souls.cli import main

if __name__ == "__main__":
    main()
