"""Persona analyzer - derives trader personality from trade history."""
import pandas as pd
from collections import Counter
from typing import List, Dict, Any
from .profile import TraderProfile


class PersonaAnalyzer:
    """Analyzes trade history to derive a trader persona."""
    
    # Tag to style mapping
    STYLE_TAGS = {
        "Momentum": ["momentum", "breakout", "volume-breakout", "trend"],
        "Value": ["value", "accumulation", "dca", "undervalued"],
        "Sentiment": ["sentiment", "hype", "community-driven", "fomo", "meme"],
        "Technical": ["technical", "rsi-divergence", "rsi", "macd", "support", "resistance"]
    }
    
    # Tags indicating high risk
    HIGH_RISK_TAGS = ["fomo", "meme", "high-risk", "early-entry", "quick-flip"]
    LOW_RISK_TAGS = ["dca", "long-term", "value", "accumulation", "stop-loss"]
    
    def __init__(self, trades_file: str):
        """Initialize with path to trades CSV file."""
        self.trades_df = pd.read_csv(trades_file)
        self._preprocess()
    
    def _preprocess(self):
        """Preprocess the trades dataframe."""
        # Convert date to datetime
        self.trades_df['date'] = pd.to_datetime(self.trades_df['date'])
        
        # Parse tags into lists
        self.trades_df['tags_list'] = self.trades_df['tags'].apply(
            lambda x: [t.strip() for t in str(x).split(',')]
        )
    
    def analyze(self) -> TraderProfile:
        """Analyze trades and generate a trader profile."""
        profile = TraderProfile()
        
        # Calculate basic stats
        profile.total_trades = len(self.trades_df)
        profile.profitable_trades = len(self.trades_df[self.trades_df['outcome'] == 'Profit'])
        profile.losing_trades = len(self.trades_df[self.trades_df['outcome'] == 'Loss'])
        profile.win_rate = profile.profitable_trades / profile.total_trades if profile.total_trades > 0 else 0
        
        # Determine typical tokens
        profile.typical_tokens = self._get_typical_tokens()
        
        # Determine trading style
        profile.style = self._determine_style()
        
        # Determine risk appetite
        profile.risk_appetite = self._determine_risk()
        
        # Determine holding period
        profile.holding_period = self._determine_holding_period()
        
        # Extract common strategies
        profile.common_strategies = self._get_common_strategies()
        
        # Get sample trades
        profile.sample_trades = self._get_sample_trades()
        
        return profile
    
    def _get_typical_tokens(self) -> List[str]:
        """Get the most frequently traded tokens."""
        token_counts = self.trades_df['asset'].value_counts()
        return token_counts.head(5).index.tolist()
    
    def _determine_style(self) -> str:
        """Determine the dominant trading style based on tags."""
        all_tags = []
        for tags in self.trades_df['tags_list']:
            all_tags.extend(tags)
        
        tag_counter = Counter(all_tags)
        
        # Score each style
        style_scores = {}
        for style, style_tags in self.STYLE_TAGS.items():
            score = sum(tag_counter.get(tag, 0) for tag in style_tags)
            style_scores[style] = score
        
        # Return the highest scoring style
        if max(style_scores.values()) == 0:
            return "Mixed"
        return max(style_scores, key=style_scores.get)
    
    def _determine_risk(self) -> str:
        """Determine risk appetite based on assets and tags."""
        all_tags = []
        for tags in self.trades_df['tags_list']:
            all_tags.extend(tags)
        
        tag_counter = Counter(all_tags)
        
        # Count high vs low risk indicators
        high_risk_score = sum(tag_counter.get(tag, 0) for tag in self.HIGH_RISK_TAGS)
        low_risk_score = sum(tag_counter.get(tag, 0) for tag in self.LOW_RISK_TAGS)
        
        # Meme coins add to risk
        meme_coins = self.trades_df[self.trades_df['asset'].isin(['DOGE', 'PEPE', 'SHIB'])]
        high_risk_score += len(meme_coins) * 0.5
        
        if high_risk_score > low_risk_score * 1.5:
            return "High"
        elif low_risk_score > high_risk_score * 1.5:
            return "Low"
        return "Medium"
    
    def _determine_holding_period(self) -> str:
        """Determine typical holding period from trade patterns."""
        # Look at tags for holding period hints
        all_tags = []
        for tags in self.trades_df['tags_list']:
            all_tags.extend(tags)
        
        tag_counter = Counter(all_tags)
        
        long_term_count = tag_counter.get('long-term', 0) + tag_counter.get('accumulation', 0)
        swing_count = tag_counter.get('swing', 0) + tag_counter.get('breakout', 0)
        intraday_count = tag_counter.get('quick-flip', 0) + tag_counter.get('scalp', 0)
        
        # Also check meme trades (usually quick)
        meme_trades = len(self.trades_df[self.trades_df['asset'].isin(['DOGE', 'PEPE', 'SHIB'])])
        swing_count += meme_trades * 0.3
        
        if long_term_count > swing_count and long_term_count > intraday_count:
            return "Long-term"
        elif intraday_count > swing_count:
            return "Intraday"
        return "Swing"
    
    def _get_common_strategies(self) -> List[str]:
        """Extract the most common trading strategies from tags."""
        all_tags = []
        for tags in self.trades_df['tags_list']:
            all_tags.extend(tags)
        
        # Filter to strategy-like tags
        strategy_tags = ['breakout', 'momentum', 'sentiment', 'technical', 
                         'rsi-divergence', 'dca', 'accumulation', 'swing',
                         'volume-breakout', 'early-entry', 'hype-exit']
        
        tag_counter = Counter(all_tags)
        strategies = [(tag, count) for tag, count in tag_counter.items() 
                     if tag in strategy_tags]
        strategies.sort(key=lambda x: x[1], reverse=True)
        
        return [s[0] for s in strategies[:5]]
    
    def _get_sample_trades(self) -> List[Dict[str, Any]]:
        """Get sample trades for context in responses."""
        samples = []
        for _, row in self.trades_df.head(10).iterrows():
            samples.append({
                'trade_id': row['trade_id'],
                'asset': row['asset'],
                'action': row['action'],
                'price': row['price'],
                'volume': row['volume'],
                'date': row['date'].strftime('%Y-%m-%d'),
                'outcome': row['outcome'],
                'tags': row['tags']
            })
        return samples
