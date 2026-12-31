# Autonomous AI Desktop Agent

> **Tell your computer what you want done. Let your AI handle the
> steps.**

An AI-powered Windows desktop assistant that understands
natural-language and voice commands, interacts with desktop applications
and websites, and completes multi-step tasks with verification and user
approval when needed.

## Overview

Instead of manually opening apps, navigating websites, clicking buttons,
and repeating everyday tasks, users describe the outcome they want. The
agent plans the work, chooses the right tools, observes what happens,
and adjusts when something fails.

**Initial target:** Windows 11\
**Application type:** Downloadable desktop app\
**Architecture:** Turborepo monorepo

## Example Tasks

-   "Open Brave."
-   "Find React developer jobs on LinkedIn that require 0--2 years of
    experience."
-   "Find PDFs in my Downloads folder and organize them into a folder."
-   "Open VS Code, create a Next.js project, and start the dev server."
-   "Research laptops under ₹80,000 and compare their specifications."
-   "Open Gmail, read the first unread email, and draft a reply."

These are examples, not hardcoded workflows. The agent should interpret
each request and determine the steps dynamically.

## How It Works

1.  **Understand** --- Convert voice to text, or accept a typed request.
2.  **Plan** --- Use an LLM and LangGraph to break the goal into steps.
3.  **Observe** --- Inspect browser content, accessibility information,
    or the desktop.
4.  **Act** --- Select and execute the appropriate tools.
5.  **Verify** --- Check whether each action succeeded.
6.  **Recover** --- Retry or replan when possible; ask the user when
    necessary.

## Technology Stack

  -----------------------------------------------------------------------
  Area                    Technology              Responsibility
  ----------------------- ----------------------- -----------------------
  Monorepo                Turborepo               Manage apps and shared
                                                  packages

  Package manager         Bun                     JavaScript/TypeScript
                                                  tooling

  Desktop                 Tauri                   Native Windows
                                                  application

  Frontend                React, TypeScript,      User interface
                          Tailwind CSS            

  API backend             ElysiaJS + Bun          Authentication, CRUD,
                                                  application APIs

  AI backend              Python + FastAPI        Agent runtime and AI
                                                  services

  Agent orchestration     LangGraph               Planning and workflow
                                                  state

  LLM                     Provider-agnostic       Reasoning and tool
                                                  selection

  Browser automation      Playwright              Browser interaction

  Desktop automation      PyAutoGUI, Windows UI   Desktop interaction
                          Automation              

  Database                PostgreSQL              Persistent application
                                                  data

  ORM                     Prisma                  TypeScript database
                                                  access

  Voice                   Whisper or equivalent;  Speech input and
                          pluggable TTS           responses

  Real-time updates       WebSockets or SSE       Stream task progress
  -----------------------------------------------------------------------

A separate vector database is not part of the initial setup. Consider
pgvector or another solution only when semantic retrieval is needed.

## Architecture

``` text
Tauri + React Desktop App
          |
          | Local communication
          v
   Python + FastAPI
   LangGraph Agent Runtime
          |
          +---- Browser tools (Playwright)
          |
          +---- Desktop tools (Windows UI Automation)
          |
          +---- LLM / Speech services

Tauri Desktop App
          |
          v
      ElysiaJS API
          |
          v
   PostgreSQL + Prisma
```

-   **Tauri + React:** Desktop UI, voice interface, task progress,
    screen preview, and approval dialogs.
-   **ElysiaJS:** Authentication, users, CRUD operations, task/session
    records, and application APIs.
-   **Python + FastAPI:** Agent planning, tool execution, browser and
    desktop automation, perception, verification, and recovery.
-   **PostgreSQL + Prisma:** Persistent application data. ElysiaJS owns
    database access initially; Python communicates through authenticated
    APIs.

The computer-control runtime must run locally on the user's Windows
machine so it can interact with the actual desktop.

## Browser and Desktop Control

The agent supports two interaction approaches and chooses based on the
task.

  -----------------------------------------------------------------------
  Task                                Preferred approach
  ----------------------------------- -----------------------------------
  Launch Brave                        Windows application launcher

  Navigate to a website               Playwright

  Click or fill a web page            Playwright when supported

  Interact with desktop apps          Windows UI Automation

  Visual interaction or unsupported   Screenshot + mouse/keyboard
  controls                            automation
  -----------------------------------------------------------------------

Playwright does not normally move the physical mouse cursor. Desktop
automation can visibly move the cursor when using mouse-control tools.

## Safety and Permissions

Actions with meaningful consequences require explicit user approval,
including:

-   Sending emails or messages
-   Submitting applications or forms
-   Making purchases
-   Deleting important files
-   Running potentially destructive commands

The agent must validate tool inputs, enforce permission boundaries, and
record important actions. It must not blindly execute arbitrary commands
generated by an LLM.

## Monorepo Structure

``` text
computer-agent/
├── apps/
│   ├── desktop/              # Tauri + React
│   │   ├── src/
│   │   └── src-tauri/
│   ├── api/                   # ElysiaJS
│   │   └── src/
│   │       └── modules/
│   │           ├── auth/
│   │           ├── users/
│   │           ├── tasks/
│   │           └── agent-sessions/
│   └── ai/                    # Python + FastAPI
│       ├── app/
│       │   ├── agents/
│       │   ├── perception/
│       │   ├── tools/
│       │   │   ├── browser/
│       │   │   └── desktop/
│       │   ├── memory/
│       │   ├── security/
│       │   └── main.py
│       ├── pyproject.toml
│       └── uv.lock
├── packages/
│   ├── db/                    # Prisma schema and migrations
│   ├── types/
│   └── config/
├── turbo.json
├── package.json
└── bun.lock
```

The structure can evolve as the project grows.

## Development Roadmap

Build incrementally. Avoid implementing every subsystem at once.

-   [ ] **Phase 1 --- Desktop foundation:** Set up the monorepo, Tauri
    UI, local FastAPI service, text commands, and application launching.
-   [ ] **Phase 2 --- Browser automation:** Integrate Playwright and
    support navigation, search, clicking, typing, and content
    extraction.
-   [ ] **Phase 3 --- Agent workflow:** Add an LLM and LangGraph
    planning, tool selection, observation, verification, and recovery.
-   [ ] **Phase 4 --- Desktop perception:** Add screenshots, Windows UI
    Automation, and mouse/keyboard control.
-   [ ] **Phase 5 --- Application backend:** Add ElysiaJS, Prisma,
    PostgreSQL, authentication, and task history.
-   [ ] **Phase 6 --- Voice and streaming:** Add speech-to-text,
    text-to-speech, and real-time task updates.
-   [ ] **Phase 7 --- Production readiness:** Improve security,
    approvals, logging, evaluations, packaging, and installation.

## Engineering Principles

-   Keep services modular and responsibilities clearly separated.
-   Use typed API contracts and validated tool inputs.
-   Keep LLM providers interchangeable.
-   Prefer browser DOM/accessibility interaction when reliable; use
    visual automation when needed.
-   Verify actions instead of assuming they succeeded.
-   Handle failures and ask for help when recovery is unsafe or
    uncertain.
-   Avoid hardcoded website-specific workflows.
-   Do not add infrastructure before there is a clear need.

## Project Goal

Build a reliable desktop AI agent that can understand what a user wants,
interact with their computer, complete useful multi-step tasks, verify
its work, and communicate naturally.

**Product philosophy:** Don't tell your computer what to click. Just
tell your AI what you want done.
