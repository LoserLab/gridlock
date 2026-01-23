# Standard Spacing Systems

This reference documents common spacing scales and rhythm patterns used in modern design systems.

## Base Unit Systems

### 8px Base Unit
**Most common system**
- Base: 8px
- Scale: [8, 16, 24, 32, 40, 48, 64, 80, 96, 128]
- Used by: Material Design, many frameworks
- Benefits: Aligns with most screen densities

### 4px Base Unit
**Finer control**
- Base: 4px
- Scale: [4, 8, 12, 16, 20, 24, 32, 40, 48, 64]
- Used by: Tailwind CSS, detailed designs
- Benefits: More granular spacing options

### 16px Base Unit
**Larger scale**
- Base: 16px
- Scale: [16, 32, 48, 64, 96, 128, 160, 192]
- Used by: Some minimalist designs
- Benefits: Enforces generous spacing

## Scale Types

### Linear Scale
**Constant increments**
```
Base: 8px
Scale: 8, 16, 24, 32, 40, 48, 56, 64, 72, 80
Pattern: +8 each step
```

**Characteristics:**
- Predictable, even progression
- Easy to remember
- Good for structured layouts
- May lack emphasis on larger values

### Exponential Scale
**Growing increments**
```
Base: 8px
Scale: 8, 16, 32, 64, 128, 256
Pattern: ×2 each step
```

**Characteristics:**
- Dramatic size differences
- Natural hierarchy
- Good for emphasis
- May have gaps in mid-range

### Modular Scale
**Ratio-based progression**
```
Base: 16px
Ratio: 1.5 (major third)
Scale: 16, 24, 36, 54, 81, 121
```

**Common ratios:**
- 1.125 (Major second)
- 1.2 (Minor third)
- 1.333 (Perfect fourth)
- 1.5 (Perfect fifth)
- 1.618 (Golden ratio)

### Fibonacci Scale
**Natural progression**
```
Scale: 8, 13, 21, 34, 55, 89
Pattern: Each number is sum of previous two
```

**Characteristics:**
- Organic, natural feel
- Pleasing proportions
- Less predictable
- Good for visual harmony

## Spacing Rhythm Patterns

### Tight Rhythm
**Compact spacing**
- Average spacing: 8-16px
- Ratio: 1-2× base unit
- Use cases: Data tables, dense content, mobile
- Feeling: Efficient, compact, information-dense

**Example scale (8px base):**
```
4, 8, 12, 16, 20, 24
```

### Neutral Rhythm
**Balanced spacing**
- Average spacing: 16-32px
- Ratio: 2-4× base unit
- Use cases: Standard content, blogs, apps
- Feeling: Comfortable, readable, balanced

**Example scale (8px base):**
```
8, 16, 24, 32, 48, 64
```

### Loose Rhythm
**Generous spacing**
- Average spacing: 32-64px
- Ratio: 4-8× base unit
- Use cases: Landing pages, portfolios, luxury brands
- Feeling: Spacious, premium, breathing room

**Example scale (8px base):**
```
16, 32, 48, 64, 96, 128
```

## Common Design System Scales

### Material Design
```
Base: 8px
Scale: [4, 8, 12, 16, 24, 32, 40, 48, 56, 64]
Type: Linear with exceptions
```

### Tailwind CSS
```
Base: 4px (1rem = 16px)
Scale: [4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96]
Sizes: xs, sm, base, lg, xl, 2xl, 3xl, 4xl...
```

### Bootstrap
```
Base: 16px (1rem)
Spacers: [4, 8, 16, 24, 48]
Classes: .m-1, .m-2, .m-3, .m-4, .m-5
```

### Carbon Design (IBM)
```
Base: 16px
Scale: [2, 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96]
Layout: [16, 24, 32, 48, 64, 96]
```

## Spacing Use Cases

### Component Spacing
**Internal padding:**
- Tight: 8-12px
- Neutral: 16-24px
- Loose: 32-48px

**Between elements:**
- Tight: 4-8px
- Neutral: 12-16px
- Loose: 24-32px

### Layout Spacing
**Section margins:**
- Tight: 24-32px
- Neutral: 48-64px
- Loose: 96-128px

**Container padding:**
- Tight: 16-24px
- Neutral: 24-32px
- Loose: 48-64px

### Typography Spacing
**Line height:**
- Tight: 1.2-1.4
- Neutral: 1.5-1.6
- Loose: 1.7-2.0

**Paragraph spacing:**
- Tight: 0.5-1em
- Neutral: 1-1.5em
- Loose: 1.5-2em

## Detection Tips

### Identifying Base Unit
1. Find the smallest consistent spacing value
2. Check if larger values are multiples
3. Common base units: 4, 8, 16
4. GCD (Greatest Common Divisor) of all spacing values

### Identifying Scale Type
**Linear indicators:**
- Even differences between values
- Example: 8, 16, 24, 32 (+8 each)

**Exponential indicators:**
- Doubling or consistent ratio
- Example: 8, 16, 32, 64 (×2 each)

**Modular indicators:**
- Consistent ratio between consecutive values
- Example: 16, 24, 36 (×1.5 each)

### Identifying Rhythm
1. Calculate average spacing value
2. Compare to base unit
3. Assess overall whitespace feel
4. Check spacing frequency distribution

### Common Spacing Values
- **4px:** Micro-spacing, tight layouts
- **8px:** Standard base unit
- **16px:** Common for medium spacing
- **24px:** Comfortable spacing
- **32px:** Section spacing
- **48px:** Large section breaks
- **64px:** Major section dividers
- **96px:** Page-level spacing

## Custom Scale Creation

### Starting from Scratch
1. Choose base unit (typically 8px)
2. Select scale type (linear, exponential, modular)
3. Generate 6-10 values
4. Test with actual content
5. Adjust as needed

### Adapting Existing Scale
1. Identify current base unit
2. Map to standard scale
3. Fill gaps if needed
4. Consolidate rarely-used values
5. Document final scale

## Responsive Spacing

### Scaling Patterns
**Proportional scaling:**
- Mobile: 0.75× desktop spacing
- Tablet: 0.875× desktop spacing
- Desktop: 1× (base scale)

**Breakpoint-based:**
- Different scale at each breakpoint
- May switch base unit (8px → 4px on mobile)

**Fluid scaling:**
- CSS clamp() for smooth transitions
- Example: `clamp(16px, 4vw, 48px)`
