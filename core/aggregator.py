from collections import Counter
from typing import List, Tuple
from models.schemas import SelfConsistencyResponse

def determine_majority_vote(paths: List[SelfConsistencyResponse]) -> Tuple[str, dict, List[str]]:
    """
    Analyzes the paths, cleans the answers, and returns the consensus.
    Returns: (majority_answer, vote_distribution, all_reasonings)
    """
    # 1. Normalize answers to prevent case/spacing mismatches
    normalized_answers = [path.final_answer.strip().lower() for path in paths]
    all_reasonings = [path.reasoning for path in paths]
    
    # 2. Count frequencies
    vote_counts = Counter(normalized_answers)
    
    # 3. Extract the winner
    # most_common(1) returns a list like: [('42', 4)]
    majority_answer, _ = vote_counts.most_common(1)[0]
    
    return majority_answer, dict(vote_counts), all_reasonings