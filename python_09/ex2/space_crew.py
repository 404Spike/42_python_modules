from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from enum import Enum
from typing import List


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validate_safety_requirements(self) -> "SpaceMission":
        # Rule 1: ID starts with M
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        # Rule 2: Leadership Check (At least one Commander or Captain)
        leadership_ranks = {Rank.COMMANDER, Rank.CAPTAIN}
        has_leader = any(m.rank in leadership_ranks for m in self.crew)
        if not has_leader:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )

        # Rule 3: Long Mission Experience (50% must have 5+ years)
        if self.duration_days > 365:
            experienced_count = sum(
                1 for m in self.crew if m.years_experience >= 5
                )
            if experienced_count < (len(self.crew) / 2):
                raise ValueError(
                    "Long missions (> 365 days) "
                    "need 50% experienced crew (5+ years)"
                )

        # Rule 4: All crew must be active
        if not all(m.is_active for m in self.crew):
            raise ValueError("All crew members must be active")

        return self


def main():
    print("Space Mission Crew Validation")
    print("=========================================")

    # 1. Valid Mission
    crew_list = [
        CrewMember(
            member_id="C01",
            name="Sarah Connor",
            rank=Rank.COMMANDER,
            age=45,
            specialization="Mission Command",
            years_experience=20,
        ),
        CrewMember(
            member_id="C02",
            name="John Smith",
            rank=Rank.LIEUTENANT,
            age=30,
            specialization="Navigation",
            years_experience=8,
        ),
        CrewMember(
            member_id="C03",
            name="Alice Johnson",
            rank=Rank.OFFICER,
            age=25,
            specialization="Engineering",
            years_experience=3,
        ),
    ]

    try:
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2026-10-01",
            duration_days=900,
            crew=crew_list,
            budget_millions=2500.0,
        )
        print("Valid mission created:")
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        print("Crew members:")
        for m in mission.crew:
            print(f"- {m.name} ({m.rank.value}) - {m.specialization}")

    except ValidationError as e:
        print(f"Error: {e}")

        print("=========================================")

    # 2. Invalid Mission (Missing leadership)
    print("Expected validation error:")
    try:
        SpaceMission(
            mission_id="M2030_TEST",
            mission_name="Test Mission",
            destination="Moon",
            launch_date=datetime.now(),
            duration_days=10,
            budget_millions=100.0,
            crew=[
                CrewMember(
                    member_id="C04",
                    name="Bob",
                    rank=Rank.CADET,
                    age=20,
                    specialization="Cleaning",
                    years_experience=0,
                )
            ],
        )
    except ValidationError as e:
        # Grabbing the specific message from our model_validator
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
