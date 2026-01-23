"""
Responsive breakpoint pattern inference for GRIDLOCK.

This module provides functions to infer responsive breakpoints and grid transformations
based on container width, spacing, and column relationships.
"""

from typing import Dict, List, Any


def infer_breakpoints(
    container_width: int,
    margins: int,
    gutters: int,
    columns: int
) -> Dict[str, Any]:
    """
    Infer responsive breakpoint patterns from grid configuration.
    
    Args:
        container_width: Desktop container width in pixels
        margins: Margin size in pixels
        gutters: Gutter size in pixels
        columns: Number of columns detected
    
    Returns:
        Dict containing:
        - detected: List of breakpoint values
        - confidence: 'low', 'medium', or 'high'
        - grid_behavior: Column count at each breakpoint
        - scaling_pattern: How spacing scales ('margin-first' or 'gutter-first')
    """
    # Standard breakpoints
    standard_breakpoints = {
        'mobile': 320,
        'mobile-lg': 480,
        'tablet': 768,
        'tablet-lg': 1024,
        'desktop': 1280,
        'desktop-lg': 1440,
        'desktop-xl': 1920
    }
    
    # Determine which breakpoints are relevant
    relevant_breakpoints = []
    for name, width in standard_breakpoints.items():
        if width <= container_width:
            relevant_breakpoints.append(f"{width}px")
    
    # Infer column behavior at each breakpoint
    grid_behavior = _infer_grid_behavior(columns, relevant_breakpoints)
    
    # Determine scaling pattern
    scaling_pattern = _determine_scaling_pattern(margins, gutters)
    
    # Calculate confidence based on container width matching standards
    confidence = _calculate_breakpoint_confidence(container_width, standard_breakpoints)
    
    return {
        'detected': relevant_breakpoints[-3:] if len(relevant_breakpoints) > 3 else relevant_breakpoints,
        'confidence': confidence,
        'grid_behavior': grid_behavior,
        'scaling_pattern': scaling_pattern
    }


def _infer_grid_behavior(columns: int, breakpoints: List[str]) -> Dict[str, str]:
    """
    Infer how the grid transforms at different breakpoints.
    
    Common patterns:
    - 12-col desktop → 8-col tablet → 4-col mobile
    - 16-col desktop → 12-col tablet → 6-col mobile
    """
    behavior = {}
    
    # Map breakpoints to device categories
    for bp in breakpoints:
        width = int(bp.replace('px', ''))
        
        if width <= 480:
            # Mobile: typically 4 columns
            behavior['mobile'] = f"{min(4, columns)}-column (inferred)"
        elif width <= 768:
            # Tablet: typically half of desktop columns
            behavior['tablet'] = f"{max(4, columns // 2)}-column (inferred)"
        elif width <= 1024:
            # Tablet landscape: slightly more than half
            if 'tablet' not in behavior:
                behavior['tablet'] = f"{max(6, columns * 2 // 3)}-column (inferred)"
        else:
            # Desktop: detected column count
            behavior['desktop'] = f"{columns}-column (detected)"
    
    return behavior


def _determine_scaling_pattern(margins: int, gutters: int) -> str:
    """
    Determine if responsive design scales margins or gutters first.
    
    Args:
        margins: Current margin size
        gutters: Current gutter size
    
    Returns:
        'margin-first' or 'gutter-first'
    """
    # If margins are larger, they likely scale first on smaller screens
    if margins >= gutters * 1.5:
        return 'margin-first'
    # If gutters are larger, they likely scale first
    elif gutters >= margins * 1.5:
        return 'gutter-first'
    # If similar, margins typically scale first
    else:
        return 'margin-first'


def _calculate_breakpoint_confidence(
    container_width: int,
    standard_breakpoints: Dict[str, int]
) -> str:
    """
    Calculate confidence in breakpoint detection.
    
    High confidence: Container width matches a standard breakpoint exactly
    Medium confidence: Container width is close to standard breakpoint
    Low confidence: Container width is unusual
    """
    standard_values = list(standard_breakpoints.values())
    
    # Check for exact match
    if container_width in standard_values:
        return 'high'
    
    # Check for close match (within 40px)
    for std_width in standard_values:
        if abs(container_width - std_width) <= 40:
            return 'medium'
    
    # Check if it's at least a round number
    if container_width % 100 == 0 or container_width % 120 == 0:
        return 'medium'
    
    return 'low'


def infer_mobile_behavior(
    desktop_margins: int,
    desktop_gutters: int,
    desktop_columns: int
) -> Dict[str, Any]:
    """
    Infer mobile layout behavior from desktop configuration.
    
    Args:
        desktop_margins: Desktop margin size
        desktop_gutters: Desktop gutter size  
        desktop_columns: Desktop column count
    
    Returns:
        Dict with inferred mobile grid configuration
    """
    # Common mobile patterns
    mobile_columns = min(4, desktop_columns // 3)
    
    # Scale margins down proportionally (typically 50-75% of desktop)
    mobile_margins = int(desktop_margins * 0.67)
    
    # Scale gutters down (typically 50-75% of desktop)
    mobile_gutters = int(desktop_gutters * 0.67)
    
    return {
        'columns': mobile_columns,
        'margins': f'{mobile_margins}px',
        'gutters': f'{mobile_gutters}px',
        'confidence': 'medium'
    }


def suggest_breakpoint_values(container_width: int) -> List[Dict[str, Any]]:
    """
    Suggest optimal breakpoint values based on detected container width.
    
    Args:
        container_width: Detected desktop container width
    
    Returns:
        List of suggested breakpoints with properties
    """
    suggestions = []
    
    # Base suggestions on common patterns
    if container_width >= 1440:
        suggestions = [
            {'breakpoint': '320px', 'columns': 4, 'container': '100%'},
            {'breakpoint': '768px', 'columns': 8, 'container': '100%'},
            {'breakpoint': '1024px', 'columns': 12, 'container': '960px'},
            {'breakpoint': '1440px', 'columns': 12, 'container': f'{container_width}px'}
        ]
    elif container_width >= 1280:
        suggestions = [
            {'breakpoint': '320px', 'columns': 4, 'container': '100%'},
            {'breakpoint': '768px', 'columns': 8, 'container': '100%'},
            {'breakpoint': '1280px', 'columns': 12, 'container': f'{container_width}px'}
        ]
    else:
        suggestions = [
            {'breakpoint': '320px', 'columns': 4, 'container': '100%'},
            {'breakpoint': '768px', 'columns': 8, 'container': '100%'},
            {'breakpoint': '1024px', 'columns': 12, 'container': f'{container_width}px'}
        ]
    
    return suggestions
