---
description: How to convert UI views into Modern-SaaS-ui-preview variants
---
# Modern SaaS UI Preview Workflow

This workflow describes the process for generating stylized, static HTML previews for the project's UI views.

## 1. Setup Preview Structure
Create a `ui_previews` directory to hold the generated variants.
```bash
mkdir -p ui_previews/modern-saas
```

## 2. Define the SaaS Design Tokens
Ensure all preview files use the common CSS variables:
- **Background**: `#0f172a`
- **Surface**: `#1e293b`
- **Primary**: `#38bdf8`
- **Glassmorphism**: `rgba(30, 41, 59, 0.7)` with `backdrop-filter: blur(8px)`

## 3. Convert Django Templates to Neutral HTML
For each target view (e.g., Dashboard, Login, Alerts):
1. Create a static `.html` file in `ui_previews/modern-saas/`.
2. Replace Django tags (`{% ... %}`, `{{ ... }}`) with realistic mock data.
3. Apply the "Modern SaaS" CSS system (Cyberpunk/Dark Mode aesthetics).

## 4. Inject Dynamic Elements
Add Chart.js or specialized CSS animations to bring the preview to life.
- **Charts**: Use `Chart.js` with translucent fills.
- **Indicators**: Use CSS `@keyframes pulse`.

## 5. Review and Refine
// turbo
1. Open the generated files in a browser to verify visual fidelity.
2. Adjust spacing and responsiveness for mobile/desktop.
