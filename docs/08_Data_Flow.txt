# 8. Data Flow

## Overview

MailPilot is designed as an AI-powered assistant that integrates with Microsoft Outlook while keeping all AI processing under the organization's control.

Microsoft 365 is used solely as the email platform. All business logic, AI inference, logging, and persistence are hosted on the organization's own infrastructure (initially locally, later on an IONOS server).

The communication between Microsoft 365 and MailPilot is performed exclusively through the Microsoft Graph API using OAuth 2.0.

---

## 8.1 High-Level Data Flow

```
┌──────────────────────────────┐
│      Microsoft Outlook       │
└──────────────┬───────────────┘
               │
               │ User opens mailbox
               ▼
┌──────────────────────────────┐
│ Microsoft Exchange Online    │
└──────────────┬───────────────┘
               │
               │ Microsoft Graph API
               ▼
═══════════════════════════════════════════════════════
                MailPilot (IONOS)
═══════════════════════════════════════════════════════

        API
         │
         ▼
   Mail Service
         │
         ▼
   Job Queue (Redis)
         │
         ▼
    AI Worker
         │
         ▼
   LLM Provider
         │
         ▼
   Ollama + Qwen3
         │
         ▼
 Draft Service
         │
         ▼
 Microsoft Graph API
         │
         ▼
 Exchange Online
         │
         ▼
 Outlook shows Draft
```

---

## 8.2 Receiving a New Email

When a new email arrives in Microsoft Exchange Online, MailPilot is notified through Microsoft Graph (either by polling or, preferably, webhooks).

The Mail Service retrieves the email metadata and content using the Graph API.

Instead of processing the request immediately, a processing job is created and placed into the internal queue.

This design prevents the API from blocking while the language model generates a response.

### Flow

```
New Email
    ↓
Microsoft Graph
    ↓
Mail Service
    ↓
Redis Queue
    ↓
Worker
```

---

## 8.3 AI Processing

The worker retrieves the queued task and prepares the prompt for the language model.

This includes:

- Email body
- Subject
- Conversation history
- User settings
- Company prompt
- Future RAG context

The worker sends the request to the configured LLM provider.

Initially this provider is **Ollama**, running locally or on the IONOS server.

The generated response is returned to the worker.

### Flow

```
Worker
    ↓
Prompt Builder
    ↓
LLM Provider
    ↓
Ollama
    ↓
Qwen3
    ↓
Generated Draft
```

---

## 8.4 Draft Creation

The generated response is not sent automatically.

Instead, MailPilot creates a Draft inside the user's mailbox via Microsoft Graph.

This guarantees that the user always remains in full control over outgoing communication.

### Flow

```
Generated Draft
    ↓
Draft Service
    ↓
Microsoft Graph
    ↓
Exchange Online
    ↓
Draft Folder
    ↓
User Review
```

---

## 8.5 Chat Interaction

The Outlook Task Pane also contains an AI chat.

The user may ask questions such as:

- Summarize this email.
- Write a friendlier reply.
- Translate this message.

The Task Pane sends the request to the backend.

The backend forwards the request to the AI Worker.

The generated answer is streamed back to the Outlook Add-in.

### Flow

```
Task Pane
    ↓
Backend
    ↓
Worker
    ↓
Ollama
    ↓
Streaming Response
    ↓
Task Pane
```

---

## 8.6 Future RAG Flow

In later versions MailPilot will integrate a Retrieval-Augmented Generation (RAG) pipeline.

Before generating a response, the AI Worker retrieves relevant company knowledge from the vector database.

Example sources:

- Company policies
- Internal documentation
- Product manuals
- Previous customer interactions
- FAQs

The retrieved context is injected into the prompt before inference.

### Future Flow

```
Worker
    ↓
Retrieve Context
    ↓
Qdrant
    ↓
Relevant Documents
    ↓
Prompt Builder
    ↓
LLM
    ↓
Response
```

---

## 8.7 Security Boundaries

The architecture intentionally separates external systems from internal AI processing.

```
Internet
    ↓
Microsoft Graph
    ↓
═══════════════════════
Trust Boundary
═══════════════════════
    ↓
MailPilot API
    ↓
Internal Network
    ↓
Redis
    ↓
Ollama
    ↓
PostgreSQL
```

Only the API communicates with Microsoft Graph.

Neither PostgreSQL, Redis nor Ollama are directly accessible from the internet.

---

## Design Principles

The data flow is based on five architectural principles:

1. **Asynchronous processing** to avoid blocking the API during AI inference.
2. **Provider abstraction** so both the mail provider and the LLM can be replaced without affecting the rest of the system.
3. **User-controlled communication** by generating drafts instead of automatically sending emails.
4. **Clear trust boundaries** that isolate external services from internal infrastructure.
5. **Scalability** through independent workers and queue-based processing, allowing the system to handle increased workloads without redesigning the architecture.
