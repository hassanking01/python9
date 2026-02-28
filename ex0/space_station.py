from pydantic import BaseModel, Field
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=3, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance:  datetime
    is_operational: bool = Field(default=True)
    notes: str = Field(default="", max_length=200)


def main():
    print('Space Station Data Validation')
    print('========================================')
    spacestation = SpaceStation(
        station_id='ISS001',
        name='International Space Station',
        crew_size=6,
        power_level=85.5,
        oxygen_level=92.3,
        last_maintenance=datetime(2026, 2, 15, 10, 30, 0),
        is_operational=True,
        notes="")
    print('Space Station Data Validation')
    print('========================================')
    print('Valid station created:')
    print('ID:', spacestation.station_id)
    print('Name:', spacestation.name)
    print('Crew:', spacestation.crew_size, 'people')
    print('Power:', f"{spacestation.power_level}%")
    print('Oxygen:', f"{spacestation.oxygen_level}%")
    print(
        'Status:',
        "Operational" if spacestation.oxygen_level else "Not Operational"
        )
    print('\n========================================')
    print('Expected validation error:')
    try:
        spacestation_2 = SpaceStation(
            station_id='ISS002',
            name='mySpace Station',
            crew_size=26,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime(2026, 2, 15, 10, 30, 0),
            is_operational=False,
            notes=""
        )
        print('Valid station created:')
        print('ID:', spacestation_2.station_id)
        print('Name:', spacestation_2.name)
        print('Crew:', spacestation_2.crew_size, 'people')
        print('Power:', f"{spacestation_2.power_level}%")
        print('Oxygen:', f"{spacestation_2.oxygen_level}%")
        print(
            'Status:',
            "Operational" if spacestation_2.oxygen_level else "Not Operational"
        )
    except Exception as e:
        error = e.errors()[0]['msg']
        print(error)


if __name__ == '__main__':
    main()
