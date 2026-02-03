"""Trader profile data class."""
from dataclasses import dataclass, field
from typing import List


@dataclass
class TraderProfile:
    """Represents a trader's personality and trading characteristics."""
    
    # Trading style
    style: str = "Momentum"  # Momentum / Value / Sentiment / Technical
    
    # Risk characteristics
    risk_appetite: str = "Medium"  # High / Medium / Low
    
    # Time horizon
    holding_period: str = "Swing"  # Intraday / Swing / Long-term
    
    # Token preferences
    typical_tokens: List[str] = field(default_factory=list)
    
    # Trading strategies used
    common_strategies: List[str] = field(default_factory=list)
    
    # Performance stats
    win_rate: float = 0.0
    total_trades: int = 0
    profitable_trades: int = 0
    losing_trades: int = 0
    
    # Sample trades for context
    sample_trades: List[dict] = field(default_factory=list)
    
    def to_prompt_string(self) -> str:
        """Generate a description for use in LLM prompts."""
        tokens_str = ", ".join(self.typical_tokens[:5]) if self.typical_tokens else "Various"
        strategies_str = ", ".join(self.common_strategies[:5]) if self.common_strategies else "Mixed"
        
        trades_summary = ""
        for trade in self.sample_trades[:5]:
            trades_summary += f"\n  - {trade['action']} {trade['asset']} at ${trade['price']} ({trade['outcome']}) - {trade['tags']}"
        
        return f"""TRADER PROFILE:
- Trading Style: {self.style}
- Risk Appetite: {self.risk_appetite}
- Holding Period: {self.holding_period}
- Typical Tokens: {tokens_str}
- Common Strategies: {strategies_str}
- Performance: {self.win_rate:.1%} win rate ({self.profitable_trades} wins, {self.losing_trades} losses out of {self.total_trades} trades)

SAMPLE TRADES:{trades_summary}
"""
    
    def __str__(self) -> str:
        return self.to_prompt_string()
