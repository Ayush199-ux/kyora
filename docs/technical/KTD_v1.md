# Kyora Technical Design (KTD)

Version 1.0

---

# Chapter 1 — Backend Folder Structure

## Purpose

This chapter defines the backend folder structure for Kyora.

Every source file must have one logical location.

The structure is designed to support long-term growth while remaining modular and maintainable.

---

# Backend Structure

backend/

app/

api/

core/

engines/

managers/

registries/

providers/

tools/

memory/

plugins/

models/

schemas/

services/

config/

database/

events/

security/

scheduler/

learning/

capabilities/

utils/

tests/

main.py

---

# Folder Responsibilities

## api/

Contains FastAPI routes.

Only receives HTTP requests.

Must never contain business logic.

---

## core/

Contains Kyora Core.

Coordinates the entire platform.

---

## engines/

Contains all Engines.

Examples

Understanding Engine

Planning Engine

Execution Engine

---

## managers/

Contains Managers.

Examples

AI Manager

Tool Manager

Plugin Manager

---

## registries/

Contains Registries.

Examples

Capability Registry

Provider Registry

Tool Registry

---

## providers/

Contains AI Providers.

Examples

Groq

OpenAI

Ollama

Google

---

## tools/

Contains every executable Tool.

Examples

Filesystem Tool

Browser Tool

Git Tool

VS Code Tool

Terminal Tool

---

## memory/

Contains Memory Framework.

---

## plugins/

Contains Plugin SDK and Plugin Loader.

---

## models/

Contains internal Python models.

Example

RequestSession

ExecutionPlan

Capability

Provider

---

## schemas/

Contains Pydantic schemas.

These are used for APIs.

---

## services/

Contains reusable business services.

---

## config/

Contains configuration.

Environment

Settings

Constants

---

## database/

Contains database implementation.

Repositories

ORM

Database Connection

Migrations

---

## events/

Contains Event System.

Future versions may use an Event Bus.

---

## security/

Contains Security Framework.

Permission validation

Risk analysis

Confirmation logic

---

## scheduler/

Contains Scheduler Framework.

---

## learning/

Contains Learning Framework.

---

## capabilities/

Contains capability definitions.

---

## utils/

Contains reusable helper utilities.

Utilities must never contain business logic.

---

## tests/

Contains all tests.

Unit Tests

Integration Tests

Performance Tests

---

# Folder Rules

Every folder has one responsibility.

Business logic must never appear inside api/.

Providers never contain planning logic.

Tools never contain AI logic.

Managers never execute operating system actions directly.

---

# Architecture Goal

The backend structure should remain:

- Modular
- Predictable
- Testable
- Extensible
- Maintainable

Every developer should immediately understand where new code belongs.