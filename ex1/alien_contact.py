from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from enum import Enum


class ContactType(Enum):
    radio = 1
    visual = 2
    physical = 3
    telepathic = 4


class AlienContact(BaseModel):
    contact_id: str = Field(..., min_length=5, max_length=15)
    timestamp: datetime = datetime.now()
    location: str = Field(..., min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(..., ge=0.0, le=10.0)
    duration_minutes: int = Field(..., le=1400, ge=1)
    witness_count: int = Field(..., le=100, ge=1)
    message_received: str = Field(default='', max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validat_data(self):
        if self.contact_id[:2] != 'AC':
            raise ValueError('contact_id must start with "AC"')
        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError('physical contact must be verified')
        if self.contact_type == ContactType.telepathic:
            if self.witness_count < 3:
                raise ValueError(
                    'Telepathic contacts must have at least 3 witness')
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                'strong signals should have messages received'
            )
        return self


def main():
    aliencontact_1 = AlienContact(
        contact_id='AC_2024_001',
        contact_type=ContactType.radio,
        location='Area 51, Nevada',
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received='Greetings from Zeta Reticul'
        )
    print(aliencontact_1)
    print('Alien Contact Log Validation')
    print('======================================')
    print('Valid contact report:')
    print('ID:', aliencontact_1.contact_id)
    print('Type:', aliencontact_1.contact_type.name)
    print('Location:', aliencontact_1.location)
    print('Signal:', f"{aliencontact_1.signal_strength}/10")
    print('Duration:', f"{aliencontact_1.duration_minutes} minutes")
    print('Witnesses:', aliencontact_1.witness_count)
    print('Message:', f"'{aliencontact_1.message_received}'")

    print('\n======================================')
    print('Expected validation error:')
    try:
        aliencontact_1 = AlienContact(
            contact_id='AC_2024_001',
            contact_type=ContactType.telepathic,
            location='Area 51, Nevada',
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            message_received='Greetings from Zeta Reticul'
            )
        print(aliencontact_1)
        print('Alien Contact Log Validation')
        print('======================================')
        print('Valid contact report:')
        print('ID:', aliencontact_1.contact_id)
        print('Type:', aliencontact_1.contact_type.name)
        print('Location:', aliencontact_1.location)
        print('Signal:', f"{aliencontact_1.signal_strength}/10")
        print('Duration:', f"{aliencontact_1.duration_minutes} minutes")
        print('Witnesses:', aliencontact_1.witness_count)
        print('Message:', f"'{aliencontact_1.message_received}'")
    except Exception as e:
        error = e.errors()[0]['msg']
        print(error.split('r, ')[1])


if __name__ == '__main__':
    main()
