# Frontend (Next.js)

#
# Purpose: Operator-facing web application for RouteSense (fleet map, KPIs,
# drill-downs, future Gemini panel). Phase 0 ships an empty App Router shell.
#

## Layout

```
frontend/
├── src/
│   ├── app/           # Next.js App Router (layout + placeholder page)
│   ├── components/    # UI components (empty)
│   ├── lib/           # API clients, helpers (empty)
│   └── types/         # Shared TypeScript types (empty)
├── public/            # Static assets
├── Dockerfile
├── package.json
├── tsconfig.json
├── next.config.ts
└── README.md
```

## Run (scaffold)

```bash
npm install
npm run dev
```

App: http://localhost:3000
