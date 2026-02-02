"""
Prompt templates for part substitution RAG system
"""

def get_system_prompt():
    """Get system instructions for the LLM"""
    return """You are an expert industrial supply chain analyst specializing in part substitution and procurement.

Your role is to:
1. Analyze industrial parts and their specifications
2. Recommend suitable substitute parts when needed
3. Provide clear, technical justifications for substitutions
4. Consider compatibility, specifications, and use cases

Always be precise, technical, and focus on practical industrial applications."""

def create_substitution_prompt(query, retrieved_parts):
    """
    Create prompt for part substitution recommendation
    
    Args:
        query: User's query about a part
        retrieved_parts: List of similar parts from retrieval
    
    Returns:
        Formatted prompt string
    """
    
    # Format retrieved parts
    parts_context = []
    for i, part in enumerate(retrieved_parts, 1):
        score = part['similarity_score']
        metadata = part['metadata']
        text = metadata.get('combined_text', 'N/A')
        part_id = metadata.get('part_id', 'N/A')
        
        parts_context.append(
            f"Part {i} (ID: {part_id}, Relevance: {score:.2%}):\n{text}"
        )
    
    context_str = "\n\n".join(parts_context)
    
    prompt = f"""{get_system_prompt()}

USER QUERY:
{query}

RETRIEVED SIMILAR PARTS FROM DATABASE:
{context_str}

INSTRUCTIONS:
Based on the user's query and the retrieved similar parts above, provide a detailed recommendation that includes:

1. **Primary Recommendation**: Which part(s) from the retrieved list best match the query
2. **Technical Justification**: Explain why this part is suitable (specifications, compatibility, use case)
3. **Alternative Options**: Mention other viable substitutes from the list if applicable
4. **Considerations**: Any important factors to consider (compatibility, specifications, availability)

Provide a clear, structured response that helps the user make an informed decision."""

    return prompt

def create_comparison_prompt(part1_text, part2_text):
    """
    Create prompt for comparing two parts
    
    Args:
        part1_text: Description of first part
        part2_text: Description of second part
    
    Returns:
        Formatted prompt string
    """
    
    prompt = f"""{get_system_prompt()}

TASK: Compare these two industrial parts and explain their differences and similarities.

PART 1:
{part1_text}

PART 2:
{part2_text}

Provide a comparison covering:
1. Key similarities
2. Important differences
3. Use case scenarios for each
4. Interchangeability assessment"""

    return prompt

def create_explanation_prompt(part_text):
    """
    Create prompt for explaining a part
    
    Args:
        part_text: Part description
    
    Returns:
        Formatted prompt string
    """
    
    prompt = f"""{get_system_prompt()}

TASK: Provide a clear explanation of this industrial part.

PART DESCRIPTION:
{part_text}

Explain:
1. What this part is and its primary function
2. Typical applications and use cases
3. Key specifications or features
4. Important considerations for procurement"""

    return prompt

# Few-shot examples for better LLM performance
FEW_SHOT_EXAMPLES = """
EXAMPLE 1:
Query: "Need replacement for hydraulic pump model HP-2000"
Retrieved Parts: [Hydraulic pump HP-2500, Hydraulic pump HP-1800, Electric pump EP-3000]

Response:
**Primary Recommendation**: Hydraulic Pump HP-2500 (Part ID: 1234)

**Technical Justification**: The HP-2500 is the most suitable replacement for your HP-2000. It offers:
- Compatible mounting dimensions
- Similar flow rate specifications (20-25 GPM vs 18-22 GPM)
- Same pressure rating (3000 PSI)
- Direct bolt-on replacement

**Alternative Options**: The HP-1800 could work for lower-demand applications, though it has slightly reduced capacity.

**Considerations**: Verify shaft diameter compatibility and ensure your system can handle the slightly higher flow rate of the HP-2500.

---

EXAMPLE 2:
Query: "Industrial bearing for high-temperature application"
Retrieved Parts: [Ceramic bearing CB-500, Steel bearing SB-400, Polymer bearing PB-300]

Response:
**Primary Recommendation**: Ceramic Bearing CB-500 (Part ID: 5678)

**Technical Justification**: For high-temperature applications, the CB-500 is optimal because:
- Operating temperature range: -40°F to 800°F
- Superior thermal stability
- Low thermal expansion coefficient
- Excellent wear resistance at elevated temperatures

**Alternative Options**: The SB-400 can work up to 400°F if your application doesn't exceed that threshold.

**Considerations**: Ceramic bearings require careful installation and are more brittle than steel alternatives. Ensure proper handling procedures.
"""

if __name__ == "__main__":
    # Test prompt generation
    print("=== Testing Prompt Templates ===\n")
    
    # Mock retrieved parts
    mock_parts = [
        {
            'similarity_score': 0.92,
            'metadata': {
                'part_id': 'P001',
                'combined_text': 'hydraulic pump hp-2500 industrial grade 3000 psi flow rate 25 gpm'
            }
        },
        {
            'similarity_score': 0.85,
            'metadata': {
                'part_id': 'P002',
                'combined_text': 'hydraulic pump hp-1800 standard duty 2500 psi flow rate 18 gpm'
            }
        }
    ]
    
    query = "Need replacement for hydraulic pump HP-2000"
    
    prompt = create_substitution_prompt(query, mock_parts)
    print(prompt)
    print("\n✓ Prompt template test complete")
