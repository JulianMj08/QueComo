# DESIGN.md
# QueComo Design System
Version: 1.0

---

## Brand

name: QueComo
type: AI Pantry Assistant

personality:
  - Calm
  - Friendly
  - Smart
  - Clean
  - Trustworthy

principles:
  - Simplicity
  - Consistency
  - Accessibility
  - Maintainability
  - Performance

---

## Style

theme: Light

look:
  - Minimal
  - Modern
  - Soft
  - Spacious

avoid:
  - Glassmorphism
  - Neumorphism
  - Heavy gradients
  - Excessive animations
  - Visual clutter

---

## Colors

primary: "#43A047"
primary-hover: "#388E3C"

secondary: "#3B82F6"
secondary-hover: "#2563EB"

background: "#F8FAFC"
surface: "#FFFFFF"

text-primary: "#1F2937"
text-secondary: "#6B7280"

border: "#E5E7EB"

success: "#22C55E"
warning: "#F59E0B"
error: "#EF4444"

---

## Typography

font: Inter

weights:
  regular: 400
  medium: 500
  semibold: 600
  bold: 700

line-height: 1.5

---

## Radius

small: 8px
medium: 12px
large: 18px
pill: 999px

---

## Shadows

card: "0 8px 30px rgba(0,0,0,.06)"
hover: "0 12px 36px rgba(0,0,0,.08)"

---

## Spacing

base: 8

scale:
  - 8
  - 16
  - 24
  - 32
  - 48
  - 64
  - 80
  - 96

---

## Buttons

primary:
  background: primary
  color: white

secondary:
  background: surface
  border: border
  color: text-primary

danger:
  background: error
  color: white

rules:
  - Full width on mobile forms
  - Rounded corners
  - Icon optional
  - Smooth hover
  - Disabled state required

---

## Inputs

rules:
  - White background
  - Border color: border
  - Radius: medium
  - Green focus
  - Error state
  - Label required

---

## Cards

rules:
  - White background
  - Large padding
  - Rounded corners
  - Soft shadow

---

## Icons

library: Lucide

style:
  - Outline
  - Consistent size
  - SVG only

---

## Layout

max-width: 1200px

container:
  desktop: 32px
  tablet: 24px
  mobile: 20px

---

## Responsive

strategy: Mobile First

breakpoints:

mobile: 0

tablet: 768

desktop: 1024

large: 1440

---

## Animation

duration: 180ms

timing: ease-in-out

rules:
  - Subtle
  - Functional
  - Never distracting

---

## Components

required:

- Button
- Input
- Card
- Modal
- Alert
- Toast
- Badge
- Loader
- Empty State

---

## Accessibility

required:

- Semantic HTML
- Keyboard navigation
- Visible focus
- Alt text
- Color contrast

---

## Performance

priorities:

- Lightweight CSS
- Reusable classes
- Minimal JavaScript
- Optimized assets

---

## Design Rules

always:

- Reuse components
- Reuse colors
- Reuse spacing
- Reuse typography

never:

- Random colors
- Inline styles
- Hardcoded spacing
- Inconsistent components

---

## Goal

The interface should feel like a modern AI assistant for managing the home pantry.

Simple.
Clean.
Fast.
Trustworthy.