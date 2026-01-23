"""
Spacing scale detection and rhythm analysis for GRIDLOCK.

This module provides functions to detect spacing scales, classify rhythm patterns,
and identify the base spacing unit from layout measurements.
"""

from typing import Dict, List, Any
from collections import Counter
import math


def detect_spacing_scale(element_gaps: List[float]) -> Dict[str, Any]:
    """
    Detect the spacing scale from measured gaps between elements.
    
    Args:
        element_gaps: List of measured spacing values in pixels
    
    Returns:
        Dict containing:
        - scale: Detected spacing scale values
        - base_unit: Base spacing unit (commonly 4 or 8)
        - type: 'linear' or 'exponential'
        - rhythm: 'tight', 'neutral', or 'loose'
        - common_values: Frequency count of spacing values
    """
    if not element_gaps:
        # Return sensible defaults
        return {
            'scale': [4, 8, 16, 24, 32, 48, 64, 96],
            'base_unit': 8,
            'type': 'exponential',
            'rhythm': 'neutral',
            'common_values': {}
        }
    
    # Round gaps to nearest 4px (common spacing unit)
    rounded_gaps = [_round_to_nearest(gap, 4) for gap in element_gaps]
    
    # Count frequency
    gap_counts = Counter(rounded_gaps)
    
    # Find base unit (GCD of common values)
    base_unit = _find_base_unit(list(gap_counts.keys()))
    
    # Extract spacing scale
    scale = _extract_spacing_scale(gap_counts, base_unit)
    
    # Classify scale type
    scale_type = _classify_scale_type(scale, base_unit)
    
    # Classify rhythm
    rhythm = _classify_rhythm(gap_counts, base_unit)
    
    return {
        'scale': scale,
        'base_unit': base_unit,
        'type': scale_type,
        'rhythm': rhythm,
        'common_values': dict(gap_counts.most_common(10))
    }


def classify_rhythm(spacing_data: Dict[str, Any]) -> str:
    """
    Classify spacing rhythm as tight, neutral, or loose.
    
    Args:
        spacing_data: Output from detect_spacing_scale()
    
    Returns:
        'tight', 'neutral', or 'loose'
    """
    scale = spacing_data.get('scale', [])
    if not scale:
        return 'neutral'
    
    # Calculate average spacing
    avg_spacing = sum(scale) / len(scale)
    
    # Classify based on average
    if avg_spacing < 20:
        return 'tight'
    elif avg_spacing > 40:
        return 'loose'
    else:
        return 'neutral'


# Private helper functions

def _round_to_nearest(value: float, base: int) -> int:
    """Round value to nearest multiple of base."""
    return int(base * round(value / base))


def _find_base_unit(values: List[int]) -> int:
    """Find the GCD of all values to determine base unit."""
    if not values:
        return 8
    
    # Filter out zeros and very small values
    filtered = [v for v in values if v >= 4]
    if not filtered:
        return 8
    
    # Calculate GCD
    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a
    
    result = filtered[0]
    for value in filtered[1:]:
        result = gcd(result, value)
    
    # Common base units are 4 or 8
    if result < 4:
        return 4
    elif result > 8:
        return 8
    else:
        return result


def _extract_spacing_scale(gap_counts: Counter, base_unit: int) -> List[int]:
    """Extract the spacing scale from gap frequency counts."""
    # Get all unique values that are multiples of base unit
    multiples = sorted([
        gap for gap in gap_counts.keys()
        if gap % base_unit == 0 and gap > 0
    ])
    
    if not multiples:
        # Return default scale based on base unit
        if base_unit == 4:
            return [4, 8, 12, 16, 24, 32, 48, 64]
        else:
            return [8, 16, 24, 32, 48, 64, 96, 128]
    
    # Build scale from most common values
    scale = []
    for mult in multiples:
        # Include if it appears frequently enough
        if gap_counts[mult] >= 2 or mult in _get_standard_scale(base_unit):
            scale.append(mult)
    
    # Ensure scale has at least 6 values
    if len(scale) < 6:
        standard = _get_standard_scale(base_unit)
        scale = sorted(set(scale + standard[:6]))
    
    return sorted(scale[:8])  # Limit to 8 values


def _get_standard_scale(base_unit: int) -> List[int]:
    """Get standard spacing scale for a base unit."""
    if base_unit == 4:
        return [4, 8, 12, 16, 20, 24, 32, 40, 48, 64]
    else:  # base_unit == 8
        return [8, 16, 24, 32, 40, 48, 64, 80, 96, 128]


def _classify_scale_type(scale: List[int], base_unit: int) -> str:
    """Classify if scale is linear or exponential."""
    if len(scale) < 3:
        return 'linear'
    
    # Check if differences are constant (linear)
    diffs = [scale[i+1] - scale[i] for i in range(len(scale)-1)]
    avg_diff = sum(diffs) / len(diffs)
    
    # Check if ratios are constant (exponential)
    ratios = [scale[i+1] / scale[i] for i in range(len(scale)-1) if scale[i] > 0]
    if ratios:
        avg_ratio = sum(ratios) / len(ratios)
        ratio_variance = sum((r - avg_ratio) ** 2 for r in ratios) / len(ratios)
        
        # If ratios are more consistent than differences, it's exponential
        diff_variance = sum((d - avg_diff) ** 2 for d in diffs) / len(diffs)
        
        if ratio_variance < diff_variance * 0.5:
            return 'exponential'
    
    return 'linear'


def _classify_rhythm(gap_counts: Counter, base_unit: int) -> str:
    """Classify spacing rhythm as tight, neutral, or loose."""
    if not gap_counts:
        return 'neutral'
    
    # Calculate weighted average spacing
    total_gaps = sum(gap_counts.values())
    weighted_avg = sum(gap * count for gap, count in gap_counts.items()) / total_gaps
    
    # Classify based on average relative to base unit
    ratio = weighted_avg / base_unit
    
    if ratio < 2.5:
        return 'tight'
    elif ratio > 5:
        return 'loose'
    else:
        return 'neutral'


def analyze_spacing_distribution(element_gaps: List[float]) -> Dict[str, Any]:
    """
    Analyze the distribution of spacing values for insights.
    
    Args:
        element_gaps: List of spacing measurements
    
    Returns:
        Dict with statistical analysis of spacing distribution
    """
    if not element_gaps:
        return {
            'min': 0,
            'max': 0,
            'mean': 0,
            'median': 0,
            'mode': 0
        }
    
    sorted_gaps = sorted(element_gaps)
    
    return {
        'min': int(sorted_gaps[0]),
        'max': int(sorted_gaps[-1]),
        'mean': int(sum(sorted_gaps) / len(sorted_gaps)),
        'median': int(sorted_gaps[len(sorted_gaps) // 2]),
        'mode': int(Counter(element_gaps).most_common(1)[0][0])
    }
