# Common Grid Patterns

This reference documents common grid system patterns found in modern web design.

## Standard Column Systems

### 12-Column Grid
**Most common grid system**
- Columns: 12
- Container: 1200px - 1440px
- Margins: 24px - 48px
- Gutters: 24px - 32px
- Use cases: Content-heavy sites, blogs, e-commerce
- Examples: Bootstrap, Material Design

**Responsive behavior:**
- Desktop (1200px+): 12 columns
- Tablet (768px-1199px): 8 columns
- Mobile (<768px): 4 columns

### 16-Column Grid
**For complex layouts**
- Columns: 16
- Container: 1440px - 1920px
- Margins: 32px - 64px
- Gutters: 16px - 24px
- Use cases: Dashboards, data-heavy interfaces
- Examples: Large enterprise applications

**Responsive behavior:**
- Desktop (1440px+): 16 columns
- Tablet (1024px-1439px): 12 columns
- Mobile (<1024px): 4-6 columns

### 8-Column Grid
**Simplified layouts**
- Columns: 8
- Container: 960px - 1200px
- Margins: 24px
- Gutters: 24px
- Use cases: Simple sites, portfolios, landing pages

**Responsive behavior:**
- Desktop (960px+): 8 columns
- Tablet (768px-959px): 6 columns
- Mobile (<768px): 4 columns

### 4-Column Grid
**Mobile-first or minimal designs**
- Columns: 4
- Container: 320px - 768px
- Margins: 16px - 24px
- Gutters: 16px
- Use cases: Mobile apps, simple landing pages

## Grid Types

### Fixed Grid
- Container has maximum width
- Centered on screen
- Margins grow on larger screens
- **Example:** `max-width: 1200px; margin: 0 auto;`

### Fluid Grid
- Container scales with viewport
- Uses percentage-based widths
- May have minimum/maximum constraints
- **Example:** `width: 90%; max-width: 1600px;`

### Hybrid Grid
- Fluid within breakpoint ranges
- Fixed at specific breakpoints
- Common in responsive frameworks
- **Example:** Fluid up to 1200px, then fixed

## Common Margin Patterns

### Fixed Margins
- Same pixel value at all breakpoints
- Simple, predictable
- May feel cramped on mobile
- **Example:** `24px` at all sizes

### Scaled Margins
- Proportional to viewport
- Better mobile experience
- **Example:** 
  - Mobile: 16px
  - Tablet: 24px
  - Desktop: 48px

### Percentage Margins
- Relative to container width
- Fully fluid
- **Example:** `5%` of container

## Gutter Patterns

### Fixed Gutters
- Consistent spacing
- Predictable alignment
- **Example:** `24px` between all columns

### Scaled Gutters
- Larger gutters on desktop
- **Example:**
  - Mobile: 16px
  - Tablet: 20px
  - Desktop: 32px

### Collapsed Gutters
- No gutter on first/last columns
- Gutters only between columns
- Creates edge-to-edge appearance

## Nested Grid Patterns

### Subdividing Columns
```
12-column page grid
  ├─ 3-column card grid (within 9 columns)
  └─ 2-column content grid (within 6 columns)
```

### Independent Nested Grids
- Nested grid independent of parent
- Own column count and gutters
- **Example:** 4-column product grid inside 8-column section

### Aligned Nested Grids
- Nested columns align to parent grid
- Maintains visual consistency
- More complex to implement

## Special Grid Cases

### Asymmetric Grids
- Unequal column widths
- **Example:** 2/3 content + 1/3 sidebar
- Typically custom, not framework-based

### Modular Grids
- Both horizontal and vertical rhythm
- Equal-height rows
- **Example:** Editorial layouts, magazines

### Compound Grids
- Multiple grid systems overlaid
- Different grids for different sections
- Advanced technique

## Detection Tips

### Identifying Column Count
1. Look for vertical alignment lines
2. Count repeating elements (cards, columns)
3. Check for consistent spacing ratios
4. Common counts: 4, 6, 8, 12, 16

### Identifying Container Width
1. Measure edge-to-edge content width
2. Common values: 960, 1200, 1280, 1440, 1920
3. Check if content stops growing at certain width
4. Look for centered content with side margins

### Identifying Margins
1. Distance from viewport edge to content
2. Often same value left and right
3. Common values: 16, 24, 32, 48, 64
4. May scale with viewport size

### Identifying Gutters
1. Space between columns
2. Measure gaps between aligned elements
3. Common values: 16, 20, 24, 32
4. Often same as or half of margins
