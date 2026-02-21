"""Settings and configuration for agents and pipeline"""

# Token limits per agent
TOKEN_LIMITS = {
    'planner': 1000,
    'researcher': 2000,
    'critic': 1500,
    'writer': 2000,
}

# Text truncation limits for state management
TEXT_LIMITS = {
    'plan': 3000,
    'research': 3500,
    'critique': 1500,
}

# RAG settings
RAG_SETTINGS = {
    'chunk_size': 500,
    'chunk_overlap': 50,
    'top_k': 3,
    'enabled': True,
}

# Search settings
SEARCH_SETTINGS = {
    'enabled': True,
    'max_results': 5,
}

# Pipeline settings
PIPELINE_SETTINGS = {
    'verbose': True,
    'show_intermediate_steps': True,
    'timeout': 300,  # 5 minutes
}

# Caching settings
CACHE_SETTINGS = {
    'enabled': True,
    'ttl': 3600,  # 1 hour in seconds
}

def get_token_limit(agent_name: str) -> int:
    """Get token limit for specific agent"""
    return TOKEN_LIMITS.get(agent_name, 1200)

def get_text_limit(field_name: str) -> int:
    """Get text truncation limit for specific field"""
    return TEXT_LIMITS.get(field_name, 3000)

def get_rag_config(key: str = None):
    """Get RAG configuration"""
    if key:
        return RAG_SETTINGS.get(key)
    return RAG_SETTINGS

def get_search_config(key: str = None):
    """Get search configuration"""
    if key:
        return SEARCH_SETTINGS.get(key)
    return SEARCH_SETTINGS
