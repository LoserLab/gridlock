"""
Layout method classification for GRIDLOCK.

This module provides functions to classify sections by their optimal implementation
method (CSS Grid vs Flexbox) based on element arrangement patterns.
"""

from typing import Dict, List, Any


def classify_layout_method(
    sections: List[Dict[str, Any]],
    grid_data: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Classify sections by optimal layout implementation method.
    
    Args:
        sections: List of section data with element arrangements
        grid_data: Parent grid system data
    
    Returns:
        Dict containing:
        - primary: Main layout method ('css-grid' or 'flexbox')
        - secondary: Secondary layout method
        - breakdown: Which sections use which method
        - confidence: Detection confidence
        - recommendation: Implementation guidance
    """
    if not sections:
        return {
            'primary': 'css-grid',
            'secondary': 'flexbox',
            'breakdown': {
                'grid': ['main-layout'],
                'flexbox': ['components']
            },
            'confidence': 'medium',
            'recommendation': 'Use CSS Grid for main layout, Flexbox for components'
        }
    
    grid_sections = []
    flexbox_sections = []
    
    for section in sections:
        method = _classify_section(section, grid_data)
        
        section_name = section.get('name', 'unknown-section')
        if method == 'grid':
            grid_sections.append(section_name)
        else:
            flexbox_sections.append(section_name)
    
    # Determine primary method (most common)
    primary = 'css-grid' if len(grid_sections) >= len(flexbox_sections) else 'flexbox'
    secondary = 'flexbox' if primary == 'css-grid' else 'css-grid'
    
    # Calculate confidence
    confidence = _calculate_classification_confidence(sections, grid_sections, flexbox_sections)
    
    # Generate recommendation
    recommendation = _generate_recommendation(primary, grid_sections, flexbox_sections)
    
    return {
        'primary': primary,
        'secondary': secondary,
        'breakdown': {
            'grid': grid_sections if grid_sections else ['main-layout'],
            'flexbox': flexbox_sections if flexbox_sections else ['components']
        },
        'confidence': confidence,
        'recommendation': recommendation
    }


def _classify_section(section: Dict[str, Any], grid_data: Dict[str, Any]) -> str:
    """
    Classify a single section as grid or flexbox based on its characteristics.
    
    Grid indicators:
    - 2D layout (rows AND columns)
    - Equal-width columns
    - Explicit gaps on both axes
    - Aligned rows and columns
    
    Flexbox indicators:
    - 1D layout (single axis)
    - Varying item widths
    - Wrapping behavior
    - Single-axis alignment
    """
    if 'children' not in section or len(section['children']) < 2:
        return 'flexbox'  # Default for simple sections
    
    children = section['children']
    
    # Check for 2D vs 1D layout
    is_2d = _is_2d_layout(children)
    
    # Check for equal widths
    has_equal_widths = _has_equal_widths(children)
    
    # Check alignment patterns
    has_row_alignment = _has_row_alignment(children)
    has_column_alignment = _has_column_alignment(children)
    
    # Score for grid vs flexbox
    grid_score = 0
    flexbox_score = 0
    
    if is_2d:
        grid_score += 2
    else:
        flexbox_score += 2
    
    if has_equal_widths:
        grid_score += 1
    else:
        flexbox_score += 1
    
    if has_row_alignment and has_column_alignment:
        grid_score += 2
    elif has_row_alignment or has_column_alignment:
        flexbox_score += 1
    
    # Check section type
    section_type = section.get('type', '').lower()
    if section_type in ['navigation', 'header', 'footer', 'button-group']:
        flexbox_score += 1
    elif section_type in ['gallery', 'card-grid', 'content-grid', 'layout']:
        grid_score += 1
    
    return 'grid' if grid_score > flexbox_score else 'flexbox'


def _is_2d_layout(children: List[Dict[str, Any]]) -> bool:
    """Check if elements are arranged in a 2D grid pattern."""
    if len(children) < 4:
        return False
    
    # Get y-positions to detect rows
    y_positions = sorted(set(c.get('y', 0) for c in children))
    
    # Get x-positions to detect columns
    x_positions = sorted(set(c.get('x', 0) for c in children))
    
    # 2D layout has multiple rows AND multiple columns
    return len(y_positions) >= 2 and len(x_positions) >= 2


def _has_equal_widths(children: List[Dict[str, Any]], tolerance: float = 10.0) -> bool:
    """Check if children have equal or similar widths."""
    widths = [c.get('width', 0) for c in children if c.get('width', 0) > 0]
    
    if len(widths) < 2:
        return False
    
    avg_width = sum(widths) / len(widths)
    
    # Check if all widths are within tolerance of average
    return all(abs(w - avg_width) <= tolerance for w in widths)


def _has_row_alignment(children: List[Dict[str, Any]], tolerance: float = 5.0) -> bool:
    """Check if elements align horizontally into rows."""
    if len(children) < 2:
        return False
    
    y_positions = [c.get('y', 0) for c in children]
    unique_y = len(set(round(y / tolerance) * tolerance for y in y_positions))
    
    # Row alignment means fewer unique Y positions than total elements
    return unique_y < len(children)


def _has_column_alignment(children: List[Dict[str, Any]], tolerance: float = 5.0) -> bool:
    """Check if elements align vertically into columns."""
    if len(children) < 2:
        return False
    
    x_positions = [c.get('x', 0) for c in children]
    unique_x = len(set(round(x / tolerance) * tolerance for x in x_positions))
    
    # Column alignment means fewer unique X positions than total elements
    return unique_x < len(children)


def _calculate_classification_confidence(
    sections: List[Dict[str, Any]],
    grid_sections: List[str],
    flexbox_sections: List[str]
) -> str:
    """Calculate confidence in layout method classification."""
    if not sections:
        return 'medium'
    
    total = len(sections)
    primary_count = max(len(grid_sections), len(flexbox_sections))
    
    # High confidence if >75% of sections use one method
    if primary_count / total > 0.75:
        return 'high'
    # Medium confidence if >50% use one method
    elif primary_count / total > 0.5:
        return 'medium'
    # Low confidence if it's close to 50/50
    else:
        return 'low'


def _generate_recommendation(
    primary: str,
    grid_sections: List[str],
    flexbox_sections: List[str]
) -> str:
    """Generate implementation recommendation based on analysis."""
    if primary == 'css-grid':
        if flexbox_sections:
            return "Use CSS Grid for main layout and structured sections, Flexbox for navigation and component-level layouts"
        else:
            return "Use CSS Grid throughout for consistent, structured layout"
    else:
        if grid_sections:
            return "Use Flexbox for main layout and components, CSS Grid for gallery or card grid sections"
        else:
            return "Use Flexbox throughout for flexible, content-driven layout"


def get_implementation_hints(layout_method: str, section_type: str) -> Dict[str, str]:
    """
    Get specific implementation hints for a section.
    
    Args:
        layout_method: 'css-grid' or 'flexbox'
        section_type: Type of section (e.g., 'navigation', 'card-grid')
    
    Returns:
        Dict with CSS property suggestions
    """
    if layout_method == 'css-grid':
        return {
            'display': 'grid',
            'grid-template-columns': 'repeat(auto-fit, minmax(300px, 1fr))',
            'gap': '24px',
            'hint': 'Use grid-template-columns and gap for consistent spacing'
        }
    else:
        return {
            'display': 'flex',
            'flex-wrap': 'wrap',
            'gap': '24px',
            'hint': 'Use flex-wrap and gap for responsive wrapping'
        }
