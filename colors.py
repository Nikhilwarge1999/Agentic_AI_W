"""Terminal color and styling utilities for agent output"""

# ANSI Color codes
RESET = '\033[0m'
BOLD = '\033[1m'
DIM = '\033[2m'
UNDERLINE = '\033[4m'

# Foreground colors
RED = '\033[91m'
GREEN = '\033[92m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
MAGENTA = '\033[95m'
CYAN = '\033[96m'
WHITE = '\033[97m'

# Background colors
BG_RED = '\033[41m'
BG_GREEN = '\033[42m'
BG_YELLOW = '\033[43m'
BG_BLUE = '\033[44m'
BG_MAGENTA = '\033[45m'
BG_CYAN = '\033[46m'

# Agent-specific colors
COLORS = {
    'planner': CYAN,
    'researcher': BLUE,
    'critic': YELLOW,
    'writer': GREEN,
    'info': WHITE,
    'success': GREEN,
    'warning': YELLOW,
    'error': RED
}

def colorize(text: str, color: str, bold: bool = False) -> str:
    """Apply color to text"""
    prefix = f"{color}{BOLD}" if bold else color
    return f"{prefix}{text}{RESET}"

def highlight_section(title: str, agent_name: str, bold: bool = True) -> str:
    """Highlight section header with agent color"""
    color = COLORS.get(agent_name.lower(), WHITE)
    return colorize(f"{'='*80}\n{title}\n{'='*80}", color, bold=bold)

def agent_message(agent_name: str, message: str) -> str:
    """Format agent message with color"""
    color = COLORS.get(agent_name.lower(), WHITE)
    return colorize(message, color, bold=True)

def success(message: str) -> str:
    """Format success message"""
    return colorize(message, COLORS['success'], bold=True)

def warning(message: str) -> str:
    """Format warning message"""
    return colorize(message, COLORS['warning'], bold=True)

def error(message: str) -> str:
    """Format error message"""
    return colorize(message, COLORS['error'], bold=True)
