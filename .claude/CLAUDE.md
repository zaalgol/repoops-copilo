# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Project overview

This repository is a learning project for Claude Code.

## Goals
- Build features safely
- Prefer small, reviewable changes
- Explain plans before major edits
- Run tests after code changes

## Stack
- Server-side: Python

## Coding rules
- Prefer clear, simple implementations
- Do not change unrelated files
- When editing APIs, update tests
- When unsure, inspect existing patterns first

## Workflow

For any non-trivial task:

1. Use the planner agent to inspect the codebase and produce a short plan
2. Use the implementer agent to make the approved changes
3. Use the reviewer agent to review the result
4. Summarize files changed, validation, and remaining risks

## Agent usage rules

- Always use the planner agent before medium or large changes
- Use the implementer agent for the actual code edits
- Always use the reviewer agent after code changes
- Do not skip validation if tests or lint commands are available
