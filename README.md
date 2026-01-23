<div align="center">
  <img src="assets/gridlock-logo.svg" alt="GRIDLOCK" width="400"/>
  
  <br/>
  <br/>
  
  **Screenshot-to-Layout-System Analyzer for Claude Skills**
  
  [![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
  [![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)]()
  [![Claude Skills](https://img.shields.io/badge/Claude-Skills-purple)]()
  
</div>

---

# GRIDLOCK

GRIDLOCK is a Claude skill that extracts structured layout systems from design screenshots.

## What It Does

- Accepts design screenshots (PNG, JPG, WebP)
- Extracts grid systems using visual analysis
- Builds a complete layout system with:
  - Grid configuration (columns, margins, gutters)
  - Spacing scales (base unit, rhythm, values)
  - Responsive breakpoints (inferred patterns)
  - Nested grid structures
  - Layout method recommendations (CSS Grid vs Flexbox)
  - Density profiles (whitespace analysis)
- Exports to structured JSON for design systems

## Installation

### For Claude Users

Install GRIDLOCK from the [Claude Skills marketplace](https://claude.ai):
1. Go to Settings → Skills
2. Search for "GRIDLOCK"
3. Click "Add Skill"

See [INSTALLATION.md](INSTALLATION.md) for detailed instructions.

### For Developers

To run locally or integrate into your own projects:

```bash
pip install numpy
python scripts/grid_analyzer.py
```

## Files

- `SKILL.md` - Instructions for Claude on how to use the skill
- `scripts/grid_analyzer.py` - Grid detection and nested grid utilities
- `scripts/spacing_analyzer.py` - Spacing scale extraction
- `scripts/breakpoint_analyzer.py` - Responsive pattern inference
- `scripts/layout_classifier.py` - CSS Grid vs Flexbox classification
- `scripts/density_analyzer.py` - Whitespace and density analysis
- `references/grid_patterns.md` - Common grid system patterns
- `references/spacing_systems.md` - Standard spacing scales

## Usage

When a user uploads a screenshot and asks for layout analysis:

1. Analyze the image using Claude's vision capabilities
2. Import and run the analyzers:
   ```python
   from scripts.grid_analyzer import detect_grid_system
   from scripts.spacing_analyzer import detect_spacing_scale
   
   grid_data = detect_grid_system(element_positions, container_width=1440)
   spacing_data = detect_spacing_scale(element_gaps)
   ```
3. Combine results into structured output
4. Save to `/mnt/user-data/outputs/` and present to user

See `SKILL.md` for complete usage instructions.

## Algorithm

1. **Visual Analysis**: Claude analyzes screenshot for alignment patterns
2. **Grid Detection**: Identify column count, margins, gutters
3. **Spacing Extraction**: Find common spacing values and base unit
4. **Breakpoint Inference**: Determine responsive patterns from container width
5. **Nested Grids**: Detect sub-grid systems within sections
6. **Layout Classification**: Recommend CSS Grid vs Flexbox by section
7. **Density Analysis**: Calculate whitespace-to-content ratios

## Output Format

### Structured JSON
```json
{
  "layoutMethod": {
    "primary": "css-grid",
    "breakdown": {...}
  },
  "grids": {
    "page": {...},
    "nested": [...]
  },
  "breakpoints": {...},
  "spacing": {...},
  "density": {...}
}
```

## Design Suite Integration

GRIDLOCK works alongside:
- **HEXED** - Color palette extraction
- **SPECIMEN** - Typography system analysis
- **DEVOURER** - Component theme generation
- **EYES PEELED** - Accessibility validation

Complete workflow: `Screenshot → GRIDLOCK + HEXED + SPECIMEN → DEVOURER → Components`

## Limitations

- Requires design screenshots (cannot analyze live sites)
- Breakpoint detection is inferred, not guaranteed
- Nested grid detection may miss complex hierarchies
- Works best with structured, grid-based designs
- Each analysis is independent (no persistence)

## Version

Current version: 1.0.0

## Author

Created by Heathen ([@heathenft](https://x.com/heathenft))

## License

MIT License

Copyright (c) 2026 Heathen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
