# Installing GRIDLOCK

GRIDLOCK is available as a Claude Skill for use in conversations with Claude.

## For Users

### Install from Claude Skills Marketplace

1. Go to [claude.ai](https://claude.ai)
2. Navigate to **Settings** → **Skills**
3. Search for **"GRIDLOCK"**
4. Click **"Add Skill"**
5. Start a new conversation and upload design screenshots

### Usage

Once installed, simply:
1. Upload design screenshots (PNG, JPG, or WebP)
2. Ask Claude to analyze the layout: *"Extract the grid system from this design"*
3. Request your preferred export format: *"Give me the spacing scale"*

## For Developers

### Running Locally

If you want to use GRIDLOCK outside of Claude:

```bash
# Clone the repository
git clone https://github.com/yourusername/gridlock-skill.git
cd gridlock-skill

# Install dependencies
pip install pillow numpy

# Run on your analysis data
python scripts/grid_analyzer.py
```

### Integration

```python
from scripts.grid_analyzer import detect_grid_system
from scripts.spacing_analyzer import detect_spacing_scale

# Analyze layout (requires element position data)
grid_data = detect_grid_system(
    element_positions,
    container_width=1440
)

spacing_data = detect_spacing_scale(element_gaps)

print(grid_data)
print(spacing_data)
```

## Requirements

- Python 3.8+
- NumPy (for statistical analysis)

All dependencies are included in Claude's environment.

## Support

- **Issues**: [GitHub Issues] TBA
- **Documentation**: See [README.md](README.md)
- **Author**: [@heathenft](https://x.com/heathenft)
