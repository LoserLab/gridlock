"""
Grid detection and analysis utilities for GRIDLOCK.

This module provides functions to detect grid systems, analyze alignment patterns,
and identify nested grid structures from layout measurements.
"""

from typing import Dict, List, Tuple, Optional, Any
from collections import Counter
import statistics


def detect_grid_system(
    element_positions: List[Dict[str, float]],
    container_width: int = 1440,
    tolerance: float = 5.0
) -> Dict[str, Any]:
    """
    Detect the underlying grid system from element positions.
    
    Args:
        element_positions: List of dicts with 'x', 'y', 'width', 'height' keys
        container_width: Total container width in pixels
        tolerance: Pixel tolerance for alignment matching (default: 5.0)
    
    Returns:
        Dict containing grid system properties:
        - columns: Number of columns detected
        - container_max_width: Container width in CSS units
        - margins: Left/right margins
        - gutters: Space between columns
        - type: 'fixed' or 'fluid'
        - confidence: Detection confidence (0-1)
    """
    if not element_positions:
        return {
            'columns': 12,
            'container_max_width': f'{container_width}px',
            'margins': '24px',
            'gutters': '24px',
            'type': 'fixed',
            'confidence': 0.0
        }
    
    # Extract x-positions (left edges)
    x_positions = [elem['x'] for elem in element_positions]
    
    # Find common vertical alignment lines
    alignment_lines = _find_alignment_lines(x_positions, tolerance)
    
    # Detect margins (leftmost and rightmost alignments)
    margin_left = min(alignment_lines) if alignment_lines else 24
    margin_right = container_width - max(alignment_lines) if alignment_lines else 24
    
    # Estimate gutter size from gaps between alignment lines
    gutters = _estimate_gutters(alignment_lines)
    
    # Estimate column count
    columns = _estimate_column_count(alignment_lines, container_width, margin_left, margin_right, gutters)
    
    # Determine if fixed or fluid
    grid_type = 'fixed' if container_width <= 1920 else 'fluid'
    
    # Calculate confidence based on alignment consistency
    confidence = _calculate_grid_confidence(alignment_lines, element_positions, tolerance)
    
    return {
        'columns': columns,
        'container_max_width': f'{container_width}px',
        'margins': f'{int(margin_left)}px',
        'gutters': f'{int(gutters)}px',
        'type': grid_type,
        'confidence': round(confidence, 2)
    }


def detect_nested_grids(
    sections: List[Dict[str, Any]],
    parent_grid: Dict[str, Any]
) -> List[Dict[str, Any]]:
    """
    Detect nested grid systems within sections.
    
    Args:
        sections: List of section data with bounding boxes and child elements
        parent_grid: Parent grid system data from detect_grid_system()
    
    Returns:
        List of nested grid structures with context and relationships
    """
    nested_grids = []
    
    for section in sections:
        if 'children' not in section or len(section['children']) < 2:
            continue
        
        # Analyze child element layout
        children = section['children']
        child_positions = [
            {'x': c['x'], 'y': c['y'], 'width': c['width'], 'height': c['height']}
            for c in children
        ]
        
        # Detect grid within this section
        section_width = section.get('width', 1200)
        child_grid = detect_grid_system(child_positions, section_width)
        
        # Only include if it's different from parent and has good confidence
        if child_grid['columns'] != parent_grid['columns'] and child_grid['confidence'] > 0.6:
            nested_grids.append({
                'context': section.get('context', 'unknown-section'),
                'type': f"{child_grid['columns']}-column",
                'parent': 'page',
                'gutters': child_grid['gutters'],
                'relationship': 'subdivides parent columns'
            })
    
    return nested_grids


def analyze_alignment(elements: List[Dict[str, float]]) -> Dict[str, List[float]]:
    """
    Analyze horizontal and vertical alignment patterns.
    
    Args:
        elements: List of element positions with x, y, width, height
    
    Returns:
        Dict with 'vertical' and 'horizontal' alignment line positions
    """
    vertical_lines = _find_alignment_lines([e['x'] for e in elements])
    horizontal_lines = _find_alignment_lines([e['y'] for e in elements])
    
    return {
        'vertical': vertical_lines,
        'horizontal': horizontal_lines
    }


# Private helper functions

def _find_alignment_lines(positions: List[float], tolerance: float = 5.0) -> List[float]:
    """Find common alignment positions within tolerance."""
    if not positions:
        return []
    
    # Round positions to nearest pixel
    rounded = [round(p) for p in positions]
    
    # Count frequency
    position_counts = Counter(rounded)
    
    # Keep positions that appear multiple times
    common_positions = [pos for pos, count in position_counts.items() if count > 1]
    
    # Cluster nearby positions
    clustered = []
    for pos in sorted(common_positions):
        if not clustered or pos - clustered[-1] > tolerance:
            clustered.append(pos)
        else:
            # Average with existing cluster
            clustered[-1] = (clustered[-1] + pos) / 2
    
    return sorted(clustered)


def _estimate_gutters(alignment_lines: List[float]) -> float:
    """Estimate gutter size from gaps between alignment lines."""
    if len(alignment_lines) < 2:
        return 24.0  # Default gutter
    
    gaps = [alignment_lines[i+1] - alignment_lines[i] 
            for i in range(len(alignment_lines)-1)]
    
    # Filter out extremely large gaps (likely not gutters)
    filtered_gaps = [g for g in gaps if g < 100]
    
    if not filtered_gaps:
        return 24.0
    
    # Use median of smaller gaps
    return statistics.median(sorted(filtered_gaps)[:len(filtered_gaps)//2])


def _estimate_column_count(
    alignment_lines: List[float],
    container_width: int,
    margin_left: float,
    margin_right: float,
    gutter: float
) -> int:
    """Estimate number of columns based on alignment lines."""
    if len(alignment_lines) < 2:
        return 12  # Default
    
    # Calculate content width
    content_width = container_width - margin_left - margin_right
    
    # Common column counts to test
    common_counts = [4, 6, 8, 12, 16]
    
    best_match = 12
    best_error = float('inf')
    
    for cols in common_counts:
        # Calculate expected column positions
        column_width = (content_width - (cols - 1) * gutter) / cols
        expected_positions = [
            margin_left + i * (column_width + gutter)
            for i in range(cols)
        ]
        
        # Calculate error (how well alignment lines match expected positions)
        error = sum(
            min(abs(line - expected) for expected in expected_positions)
            for line in alignment_lines
        ) / len(alignment_lines)
        
        if error < best_error:
            best_error = error
            best_match = cols
    
    return best_match


def _calculate_grid_confidence(
    alignment_lines: List[float],
    elements: List[Dict[str, float]],
    tolerance: float
) -> float:
    """Calculate confidence score for grid detection."""
    if not alignment_lines or not elements:
        return 0.0
    
    # Check how many elements align to detected lines
    aligned_count = 0
    for elem in elements:
        for line in alignment_lines:
            if abs(elem['x'] - line) <= tolerance:
                aligned_count += 1
                break
    
    # Confidence is ratio of aligned elements
    confidence = aligned_count / len(elements)
    
    # Bonus for having multiple alignment lines
    if len(alignment_lines) >= 4:
        confidence = min(1.0, confidence * 1.2)
    
    return confidence
