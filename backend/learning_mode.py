"""
learning_mode.py
Core module for Dysgraphia Learning Mode.

This module focuses on:
- Gentle, supportive learning
- Building writing skills step‑by‑step
- Practicing at the user's own pace
- Tracking progress without pressure
"""

from typing import Dict, List, Optional
import datetime


class LearningExercise:
    """
    Represents a single learning exercise.
    Each exercise focuses on one specific skill:
    - letter formation
    - spacing
    - sequencing
    - phonetic spelling
    - handwriting fluency
    """

    def __init__(self, title: str, description: str, difficulty: int = 1):
        self.title = title
        self.description = description
        self.difficulty = difficulty  # 1–5
        self.created_at = datetime.datetime.now()

    def to_dict(self) -> Dict:
        return {
            "title": self.title,
            "description": self.description,
            "difficulty": self.difficulty,
            "created_at": str(self.created_at),
        }


class LearningProgress:
    """
    Tracks a user's progress in a no-pressure way.
    Does NOT score harshly—focuses on improvement and positive reinforcement.
    """

    def __init__(self):
        self.completed_exercises: List[Dict] = []
        self.skill_levels: Dict[str, float] = {
            "letter_formation": 0.0,
            "spacing": 0.0,
            "spelling": 0.0,
            "fluency": 0.0,
        }

    def update_skill(self, skill: str, amount: float):
        if skill in self.skill_levels:
            self.skill_levels[skill] = max(0.0, min(1.0, self.skill_levels[skill] + amount))

    def record_exercise(self, exercise: LearningExercise, reflection: Optional[str] = None):
        self.completed_exercises.append({
            "exercise": exercise.to_dict(),
            "reflection": reflection or "",
            "completed_at": str(datetime.datetime.now()),
        })


class LearningMode:
    """
    Main controller for Learning Mode.
    Responsible for:
    - Loading exercises
    - Recommending exercises gently
    - Tracking progress
    - Supporting user-paced learning
    """

    def __init__(self):
        self.progress = LearningProgress()
        self.exercises: List[LearningExercise] = []

    # -------------------------
    # EXERCISE MANAGEMENT
    # -------------------------

    def add_exercise(self, exercise: LearningExercise):
        self.exercises.append(exercise)

    def list_exercises(self) -> List[Dict]:
        return [ex.to_dict() for ex in self.exercises]

    # -------------------------
    # RECOMMENDATION SYSTEM
    # -------------------------

    def recommend_next(self) -> Optional[LearningExercise]:
        """
        Recommends a gentle next exercise based on skill levels.
        Uses the skill with the lowest current value.
        """

        if not self.exercises:
            return None

        # Pick the weakest skill
        weakest_skill = min(self.progress.skill_levels, key=self.progress.skill_levels.get)

        # Filter relevant exercises (simple version)
        skill_keywords = {
            "letter_formation": "letter",
            "spacing": "space",
            "spelling": "spell",
            "fluency": "sentence",
        }

        keyword = skill_keywords.get(weakest_skill, "")
        matching = [e for e in self.exercises if keyword in e.title.lower()]

        return matching[0] if matching else self.exercises[0]

    # -------------------------
    # COMPLETION HANDLING
    # -------------------------

    def complete_exercise(self, exercise: LearningExercise, reflection: Optional[str] = None):
        """
        When the user completes an exercise:
        - Update progress
        - Provide encouragement
        """

        # Gentle improvement increment
        self.progress.update_skill("letter_formation", 0.02)
        self.progress.update_skill("spacing", 0.02)
        self.progress.update_skill("spelling", 0.02)
        self.progress.update_skill("fluency", 0.02)

        self.progress.record_exercise(exercise, reflection)

        return "Great job! You're improving—keep going at your own pace."


# -------------------------
# MODULE INITIALIZATION
# -------------------------

def init_default_learning_mode() -> LearningMode:
    """
    Creates a LearningMode instance with a standard set of beginner exercises.
    """

    lm = LearningMode()

    lm.add_exercise(LearningExercise(
        title="Letter Formation Basics",
        description="Practice forming simple letters with guides.",
        difficulty=1
    ))

    lm.add_exercise(LearningExercise(
        title="Spacing Warm‑Up",
        description="Practice adding spaces between words using visual cues.",
        difficulty=1
    ))

    lm.add_exercise(LearningExercise(
        title="Phonetic Spelling Practice",
        description="Match sounds to letters gently.",
        difficulty=2
    ))

    lm.add_exercise(LearningExercise(
        title="Sentence Flow Exercise",
        description="Write short sentences focusing on clarity and comfort.",
        difficulty=2
    ))

    return lm

