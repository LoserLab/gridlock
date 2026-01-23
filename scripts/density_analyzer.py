"""
Density and whitespace analysis for GRIDLOCK.

This module provides functions to analyze section density, calculate whitespace ratios,
and classify content-to-space relationships.
"""

from typing import Dict, List, Any


def analyze_section_density(sections: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Analyze density and whitespace for each section.
    
    Args:
        sections: List of section data with bounding boxes and content
    
    Returns:
        Dict containing:
        - overall: Overall density classification
        - sections: Per-section density analysis
    """
    if not sections:
        return {
            'overall': 'neutral',
            'sections': {}
        }
    
    section_densities = {}
    density_values = []
    
    for section in sections:
        section_name = section.get('name', 'unknown-section')
        
        # Calculate density for this section
        density_data = _calculate_section_density(section)
        section_densities[section_name] = density_data
        density_values.append(density_data['whitespace_ratio'])
    
    # Calculate overall density
    avg_whitespace = sum(density_values) / len(density_values) if density_values else 0.4
    overall = _classify_density_from_ratio(avg_whitespace)
    
    return {
        'overall': overall,
        'sections': section_densities
    }


def _calculate_section_density(section: Dict[str, Any]) -> Dict[str, Any]:
    """
    Calculate density metrics for a single section.
    
    Args:
        section: Section data with bounding box and children
    
    Returns:
        Dict with density classification and whitespace ratio
    """
    section_area = section.get('width', 1000) * section.get('height', 500)
    
    # Calculate total content area
    content_area = 0
    if 'children' in section:
        for child in section['children']:
            width = child.get('width', 0)
            height = child.get('height', 0)
            content_area += width * height
    
    # Calculate whitespace ratio
    whitespace_ratio = max(0, (section_area - content_area) / section_area) if section_area > 0 else 0.5
    
    # Classify density
    density = _classify_density_from_ratio(whitespace_ratio)
    
    return {
        'density': density,
        'whitespace_ratio': round(whitespace_ratio, 2)
    }


def _classify_density_from_ratio(whitespace_ratio: float) -> str:
    """
    Classify density as tight, neutral, or spacious based on whitespace ratio.
    
    Args:
        whitespace_ratio: Ratio of whitespace to total area (0-1)
    
    Returns:
        'tight', 'neutral', or 'spacious'
    """
    if whitespace_ratio < 0.3:
        return 'tight'
    elif whitespace_ratio > 0.55:
        return 'spacious'
    else:
        return 'neutral'


def calculate_content_to_space_ratio(section: Dict[str, Any]) -> float:
    """
    Calculate the ratio of content to whitespace.
    
    Args:
        section: Section data with dimensions and children
    
    Returns:
        Ratio of content area to total area
    """
    section_area = section.get('width', 1000) * section.get('height', 500)
    
    content_area = 0
    if 'children' in section:
        for child in section['children']:
            width = child.get('width', 0)
            height = child.get('height', 0)
            content_area += width * height
    
    return content_area / section_area if section_area > 0 else 0.5


def suggest_density_adjustments(
    current_density: str,
    target_density: str
) -> Dict[str, Any]:
    """
    Suggest spacing adjustments to achieve target density.
    
    Args:
        current_density: Current density classification
        target_density: Desired density classification
    
    Returns:
        Dict with adjustment suggestions
    """
    if current_density == target_density:
        return {
            'adjustments_needed': False,
            'message': f'Current density ({current_density}) matches target'
        }
    
    adjustments = {
        'adjustments_needed': True,
        'current': current_density,
        'target': target_density,
        'suggestions': []
    }
    
    # From tight to neutral/spacious
    if current_density == 'tight' and target_density in ['neutral', 'spacious']:
        adjustments['suggestions'] = [
            'Increase padding within elements',
            'Add more whitespace between sections',
            'Increase line-height for text content',
            'Use larger spacing scale values'
        ]
        if target_density == 'spacious':
            adjustments['suggestions'].append('Consider reducing content density per section')
    
    # From spacious to neutral/tight
    elif current_density == 'spacious' and target_density in ['neutral', 'tight']:
        adjustments['suggestions'] = [
            'Reduce padding within elements',
            'Decrease spacing between sections',
            'Use smaller spacing scale values',
            'Consider adding more content per section'
        ]
        if target_density == 'tight':
            adjustments['suggestions'].append('Minimize whitespace to essential gaps only')
    
    # From neutral to tight
    elif current_density == 'neutral' and target_density == 'tight':
        adjustments['suggestions'] = [
            'Reduce padding by 25-40%',
            'Use tighter spacing scale',
            'Minimize gaps between elements'
        ]
    
    # From neutral to spacious
    elif current_density == 'neutral' and target_density == 'spacious':
        adjustments['suggestions'] = [
            'Increase padding by 40-60%',
            'Use more generous spacing scale',
            'Add breathing room between sections'
        ]
    
    return adjustments


def analyze_visual_weight(sections: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Analyze visual weight distribution across sections.
    
    Args:
        sections: List of section data
    
    Returns:
        Dict with visual weight analysis
    """
    if not sections:
        return {
            'distribution': 'balanced',
            'heavy_sections': [],
            'light_sections': []
        }
    
    heavy_sections = []
    light_sections = []
    
    for section in sections:
        section_name = section.get('name', 'unknown-section')
        density_data = _calculate_section_density(section)
        
        # Heavy sections have low whitespace (tight density)
        if density_data['whitespace_ratio'] < 0.3:
            heavy_sections.append(section_name)
        # Light sections have high whitespace (spacious density)
        elif density_data['whitespace_ratio'] > 0.55:
            light_sections.append(section_name)
    
    # Determine overall distribution
    total = len(sections)
    heavy_count = len(heavy_sections)
    light_count = len(light_sections)
    
    if heavy_count > total * 0.6:
        distribution = 'content-heavy'
    elif light_count > total * 0.6:
        distribution = 'space-heavy'
    else:
        distribution = 'balanced'
    
    return {
        'distribution': distribution,
        'heavy_sections': heavy_sections,
        'light_sections': light_sections
    }


def get_density_recommendations(density: str) -> Dict[str, str]:
    """
    Get implementation recommendations based on density classification.
    
    Args:
        density: 'tight', 'neutral', or 'spacious'
    
    Returns:
        Dict with spacing and padding recommendations
    """
    recommendations = {
        'tight': {
            'padding': 'Use compact padding (8-16px)',
            'spacing': 'Minimal gaps between elements (8-16px)',
            'line_height': 'Standard line-height (1.4-1.5)',
            'use_case': 'Data-dense interfaces, dashboards, tables'
        },
        'neutral': {
            'padding': 'Moderate padding (16-24px)',
            'spacing': 'Comfortable gaps between elements (16-32px)',
            'line_height': 'Comfortable line-height (1.5-1.6)',
            'use_case': 'Standard content, blogs, documentation'
        },
        'spacious': {
            'padding': 'Generous padding (24-48px)',
            'spacing': 'Ample gaps between elements (32-64px)',
            'line_height': 'Relaxed line-height (1.6-1.8)',
            'use_case': 'Landing pages, marketing sites, portfolios'
        }
    }
    
    return recommendations.get(density, recommendations['neutral'])
