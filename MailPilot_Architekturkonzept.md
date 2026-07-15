# MailPilot -- Architekturkonzept (Enterprise-Ready)

## 1. Vision

MailPilot ist ein intelligenter E-Mail-Assistent für Microsoft Outlook.

### Ziele

-   E-Mails analysieren
-   Antwortentwürfe erzeugen
-   Chat mit dem Nutzer
-   Später RAG (Unternehmenswissen)
-   Vollständig kontrollierte KI-Infrastruktur

**Grundsatz:** Der Assistent versendet niemals automatisch E-Mails. Er
erstellt ausschließlich Vorschläge oder Entwürfe.

------------------------------------------------------------------------

# 2. Entwicklungsstrategie

## Phase 1 -- Lokaler Prototyp

-   Python
-   FastAPI
-   Ollama
-   Qwen3
-   Outlook Add-in
-   Lokale Entwicklung

## Phase 2 -- Serverbetrieb

-   Deployment auf IONOS
-   PostgreSQL
-   Worker
-   HTTPS

## Phase 3 -- Enterprise

-   Mehrbenutzerbetrieb
-   Rollen
-   RAG
-   Monitoring
-   Skalierung

------------------------------------------------------------------------

# 3. Zielarchitektur

    Microsoft 365 (Exchange Online)
              │
     Microsoft Graph API
              │
          HTTPS/OAuth2
              │
    ────────────────────────────────────
          IONOS Server
    ────────────────────────────────────

    Nginx
     │
    FastAPI
     │
    Mail Services
     │
    Job Queue (Redis)
     │
    AI Worker
     │
    LLM Service
     │
    Ollama
     │
    Qwen3

    PostgreSQL
    Qdrant (später)
    Monitoring

------------------------------------------------------------------------

# 4. Datenfluss

1.  Neue E-Mail trifft ein.
2.  Microsoft Graph meldet die Mail.
3.  MailPilot legt einen Job in die Queue.
4.  Ein AI-Worker verarbeitet den Job.
5.  Qwen erzeugt einen Antwortentwurf.
6.  Der Entwurf wird über Microsoft Graph gespeichert.
7.  Outlook zeigt den Entwurf an.

------------------------------------------------------------------------

# 5. Warum Queue statt direkter KI-Aufrufe?

Ohne Queue: API wartet auf die KI.

Mit Queue: - API bleibt schnell - Mehrere Worker möglich - Skalierbar -
Robuster bei Last

------------------------------------------------------------------------

# 6. Softwarearchitektur

## Provider

MailProvider - GraphProvider - IMAPProvider (optional)

LLMProvider - OllamaProvider - vLLMProvider (später) -
AzureOpenAIProvider (optional)

Dadurch bleibt der Rest des Systems unverändert.

------------------------------------------------------------------------

# 7. Sicherheitskonzept

## Öffentlich erreichbar

-   HTTPS (443)
-   Reverse Proxy (Nginx)

## Nur intern erreichbar

-   Ollama
-   PostgreSQL
-   Redis
-   Qdrant

## Authentifizierung

-   Microsoft OAuth2 / Entra ID

## Weitere Maßnahmen

-   TLS
-   Firewall
-   Least Privilege
-   Audit Logging
-   Keine Secrets im Code
-   SSH nur mit Schlüsseln

------------------------------------------------------------------------

# 8. Datenhaltung

PostgreSQL

Tabellen: - Users - Organizations - MailJobs - Drafts - Chats -
Settings - AuditLogs

------------------------------------------------------------------------

# 9. Containerisierung

Nicht für die erste Entwicklungsphase nötig.

Empfehlung: - Entwicklung ohne Docker - Deployment auf IONOS mit Docker
Compose - Optional später Kubernetes

------------------------------------------------------------------------

# 10. Roadmap

V0.1 Projektstruktur

V0.2 LLM-Anbindung

V0.3 Outlook lesen

V0.4 Antwort generieren

V0.5 Entwürfe speichern

V0.6 Task Pane

V0.7 Chat

V0.8 RAG

V1.0 Enterprise Deployment

------------------------------------------------------------------------

# 11. Architekturprinzipien

-   Lose Kopplung
-   Klare Services
-   Provider Pattern
-   Asynchrone Verarbeitung
-   Erweiterbar statt hart verdrahtet
-   Sicherheit von Anfang an
-   Cloud-unabhängig
-   Austauschbare LLMs
-   Austauschbare Mailprovider

------------------------------------------------------------------------

# 12. Leitgedanke

Entwickle den Prototyp so einfach wie möglich, aber die Architektur so,
dass sie später ohne Neuschreiben zu einer Enterprise-Lösung wachsen
kann.
