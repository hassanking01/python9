from enum import Enum
from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from typing import List


class CrewRank(Enum):
    cadet = 1
    officer = 2
    lieutenant = 3
    captain = 4
    commander = 5


class CrewMember(BaseModel):
    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=2, max_length=50)
    rank: CrewRank
    age: int = Field(..., le=80, ge=18)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., le=50, ge=0)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(..., le=3650, ge=1)
    crew: List[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def Validate_mission(self):
        if self.mission_id[0] != 'M':
            raise ValueError('Mission ID must start with "M"')
        captains_commanders = [
            member for member in self.crew
            if member.rank == CrewRank.captain
            or member.rank == CrewRank.commander
        ]
        if not captains_commanders:
            raise ValueError('Mission must have at least one'
                             'Commander or Captain')
        experienced_crew = [
            member for member in self.crew
            if member.years_experience > 5
        ]
        if (
                self.duration_days > 365
                and len(experienced_crew) < len(self.crew) // 2
        ):
            raise ValueError('Long missions (> 365 days) need 50% '
                             'experienced crew (5+ years)')
        none_active_members = [
            member for member in self.crew
            if not member.is_active
        ]
        if none_active_members:
            raise ValueError('All crew members must be active')
        return self


def main():
    crew = [
            {
                "member_id": "CM003",
                "name": "Sarah Connor ",
                "rank": CrewRank.commander,
                "age": 35,
                "specialization": "Mission Command",
                "years_experience": 15,
                "is_active": True
            },
            {
                "member_id": "CM002",
                "name": "John Smith",
                "rank": CrewRank.lieutenant,
                "age": 43,
                "specialization": "Navigation",
                "years_experience": 30,
                "is_active": True
            },
            {
                "member_id": "CM001",
                "name": "Alice Johnso",
                "rank": CrewRank.officer,
                "age": 43,
                "specialization": "Engineering",
                "years_experience": 19,
                "is_active": True
            }
    ]
    mission_data = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": "2024-03-30T00:00:00",
        "duration_days": 900,
        "crew": [
            CrewMember(**member) for member in crew
        ],
        "mission_status": "planned",
        "budget_millions": 2500.0
    }
    mission = SpaceMission(**mission_data)
    print('Space Mission Crew Validation')
    print('=========================================')
    print('Valid mission created:')
    print('Mission:', mission.mission_name)
    print('ID:', mission.mission_id)
    print('Destination:', mission.destination)
    print('Duration:', f"{mission.duration_days} days")
    print('Budget:', f"${mission.budget_millions}M")
    print('Crew size:', len(mission.crew))
    print('Crew members:')
    for member in mission.crew:
        print(
            '-',
            member.name,
            f'({member.rank.name})',
            '-',
            member.specialization
        )
    print('\n=========================================')
    print('Expected validation error:')
    try:
        crew_2 = [
            {
                "member_id": "CM003",
                "name": "Sarah Connor ",
                "rank": CrewRank.cadet,
                "age": 35,
                "specialization": "Mission Command",
                "years_experience": 15,
                "is_active": True
            },
            {
                "member_id": "CM002",
                "name": "John Smith",
                "rank": CrewRank.cadet,
                "age": 43,
                "specialization": "Navigation",
                "years_experience": 30,
                "is_active": True
            },
            {
                "member_id": "CM001",
                "name": "Alice Johnso",
                "rank": CrewRank.cadet,
                "age": 43,
                "specialization": "Engineering",
                "years_experience": 19,
                "is_active": True
            }
        ]
        mission_data_2 = {
            "mission_id": "M2024_MARS",
            "mission_name": "Mars Colony Establishment",
            "destination": "Mars",
            "launch_date": "2027-03-30T00:00:00",
            "duration_days": 950,
            "crew": [
                CrewMember(**member) for member in crew_2
            ],
            "mission_status": "planned",
            "budget_millions": 6560.0
        }
        mission = SpaceMission(**mission_data_2)
        print('Space Mission Crew Validation')
        print('=========================================')
        print('Valid mission created:')
        print('Mission:', mission.mission_name)
        print('ID:', mission.mission_id)
        print('Destination:', mission.destination)
        print('Duration:', f"{mission.duration_days} days")
        print('Budget:', f"${mission.mission_name}M")
        print('Crew size:', len(mission.crew))
        print('Crew members:')
        for member in mission.crew:
            print(
                '-',
                member.name,
                f'({member.rank.name})',
                '-',
                member.specialization
            )
    except Exception as e:
        error = e.errors()[0]['msg']
        print(error.split('or, ')[1])


if __name__ == '__main__':
    main()
