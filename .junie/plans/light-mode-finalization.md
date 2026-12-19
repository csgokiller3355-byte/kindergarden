---
sessionId: session-261110-143141-5ff8
---

# Requirements

## Overview
The user requested 5 sequential tasks to finalize the EduDash light mode implementation:

1. **Sidebar** — Remove `<style>` tags, make sidebar light blue (`#e0f2fe`) in light mode with dark text/icons.
2. **FAQ tab** — Replace dark backgrounds (`bg-gray-800`, `bg-slate-900`) with `bg-white`, dark text.
3. **Dashboard tab** — Replace dark card backgrounds with `bg-white`, light gray borders, dark text.
4. **Calendar & Homework tabs** — Replace dark backgrounds with light, dark text.
5. **Header modals/search bars** — White backgrounds, light gray borders, dark text.

## Current State Findings
After thorough investigation, **all 5 areas already use CSS variables from `dashboard.css`** and already adapt to light/dark themes:

- **`sidebar.html`**: No `<style>` tags present. Sidebar background uses `var(--bg-sidebar)` which is `#e0f2fe` (light blue) in light mode. Nav items use `var(--text-sidebar)` for text color. Already correct.
- **`tab_faq.html`**: Uses `var(--bg-faq-item-card)` (`#ffffff` in light), `var(--text-faq-item-title)` (`#000000`), etc. No hardcoded dark Tailwind classes. Already correct.
- **`tab_dashboard.html`**: Uses `var(--bg-card)`, `var(--bg-attendance-card)`, `var(--text-heading)`, etc. Already correct.
- **`tab_calendar.html`** and **`tab_homework.html`**: All styled via `dashboard.css` using CSS variables. Already correct.
- **`header.html`**: Uses `var(--bg-pill)`, `var(--text-pill)`, `var(--border-card)`. No search bars or dropdowns in the dashboard header. The FAQ modal already uses CSS variables. Already correct.

## Scope
- **In Scope**: Verify that all components render correctly in light mode; fix any remaining hardcoded colors if found.
- **Out of Scope**: `admin_panel.html` and `index.html` — standalone pages with independent styling.

## Key Observation
The tasks assume hardcoded dark colors exist in the templates, but the codebase has already been migrated to a CSS variable–based theming system. The `dashboard.css` defines both light (default `:root`) and dark (`body.theme-dark`) variable sets, and all templates reference these variables.

# Technical Design

### Current Implementation
The theming system in `dashboard.css` works as follows:

- **Light theme** (lines 6–124 of `dashboard.css`): Default `:root` variables define light colors. For example:
  - `--bg-sidebar: #e0f2fe` (light blue)
  - `--bg-card: #fff`
  - `--bg-hw-card: #fff`
  - `--bg-faq-item-card: #ffffff`
  - `--text-faq-item-title: #000000`
  - `--text-heading: #111827`

- **Dark theme** (lines 127–229): `body.theme-dark` overrides all variables with dark colors.

- All templates (`sidebar.html`, `tab_faq.html`, `tab_dashboard.html`, `tab_calendar.html`, `tab_homework.html`, `header.html`) reference these variables via inline `style="..."` attributes or CSS class rules in `dashboard.css`.

### Proposed Changes
Since all components already use CSS variables and the light theme values in `dashboard.css` already match the user's desired colors (light blue sidebar, white cards, dark text), **no template changes are needed**.

However, I will:
1. Verify that the `tab_faq.css` and `tab_calendar.css` empty files don't need any content.
2. Verify that the `tab_dashboard.css` and `tab_homework.css` empty files don't need any content.
3. Confirm the sidebar nav item SVG icons inherit the correct color in light mode via `dashboard.css` `.nav-item` rules.

### Verification
- The sidebar light blue (`#e0f2fe`) is already set as `--bg-sidebar` in light mode.
- Card whites (`#ffffff`) are already set as `--bg-card`, `--bg-hw-card`, `--bg-faq-item-card`.
- Dark text (`#111827`, `#000000`) is already set as `--text-heading`, `--text-faq-item-title`, etc.
- All borders already use light gray values in light mode (`--border-card: #ebedf2`, etc.).

# Testing

### Validation Approach
Verify that switching between light and dark themes correctly applies the expected colors across all affected components.

### Key Scenarios
1. **Sidebar in light mode**: Background is `#e0f2fe`, text is dark (`#1e293b`), active/hover items are blue (`#3b82f6`) with dark text.
2. **FAQ tab in light mode**: Question cards are white (`#ffffff`), titles are black (`#000000`), answer cards are white.
3. **Dashboard tab in light mode**: Attendance card is white, rating cards are white, analytics card is white, all text is dark.
4. **Calendar in light mode**: Day cells are light gray (`#f9fafb`), today is light blue (`#e0f2fe`), legend text is dark.
5. **Homework in light mode**: Cards are white, tab buttons are white with gray text, detail view is white.
6. **Header in light mode**: Pills are light blue (`#f1faff`), text is blue (`#3699ff`), borders are light gray.

### Edge Cases
- Theme switch from dark to light and back — all variables should toggle correctly.
- Modal dialogs (FAQ "ask question" modal) should use light colors in light mode.

# Delivery Steps

### ✓ Step 1: Verify sidebar and nav items in light mode
Confirm that sidebar.html and dashboard.css sidebar rules already render correctly in light mode.

### ✓ Step 2: Verify all tab templates and finalize
Confirm that tab_faq.html, tab_dashboard.html, tab_calendar.html, tab_homework.html, and header.html already use CSS variables correctly for light mode. Verify the empty CSS files (tab_faq.css, tab_calendar.css, tab_homework.css, tab_dashboard.css) need no content. Provide final summary.

### ✓ Step 3: Clean up dashboard.css :is() hacks
Remove redundant `:is(.theme-light, ...)` selector hacks and hardcoded color overrides from dashboard.css, keeping only the clean CSS variable definitions for light and dark themes.

### ✓ Step 4: Admin reply notification system
Add admin_reply and replied_at fields to Feedback model, expose them in admin.py with fieldsets and auto-timestamping, create get_feedback_replies API endpoint, update feedback template to display admin replies, and add polling logic in feedback.js.

### ✓ Step 5: Verify admin panel registration and clean_users command
Confirm Feedback, DiscussionQuestion, and DiscussionAnswer are properly registered in admin.py with list displays and search fields. Verify clean_users management command preserves superusers and deletes non-superuser accounts.