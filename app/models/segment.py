from dataclasses import dataclass

@dataclass
class TranscriptSegment:
    start_ms: int
    end_ms: int
    text: str

    def __post_init__(self):
        if self.start_ms < 0:
            raise ValueError("Start time cannot be negative.")
        
        if self.end_ms < self.start_ms:
            raise ValueError("End time cannot be earlier than start time.")
        
        if not self.text.strip():
            raise ValueError("Transcript text cannot be empty.")

    @property
    def duration_ms(self) -> int:
        return self.end_ms - self.start_ms
    
    def to_dict(self) -> dict:
        return {
            "start_ms": self.start_ms,
            "end_ms": self.end_ms,
            "text": self.text
        }