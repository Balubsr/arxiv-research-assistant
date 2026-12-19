from abc import ABC, abstractmethod
from typing import Dict, Any, ContextManager, List, Optional

from sqlalchemy.orm import Session


class BaseDatabase(ABC):
    """Base class for database operations"""


    @abstractmethod
    def startup(self) -> None:
        """Initialize the database connection"""


    @abstractmethod
    def teardown(self) -> None:
        """close the database connection"""


    @abstractmethod
    def get_session(self) -> ContextManager[Session]:
        """Get a database connection"""


class BaseRepository(ABC):
    """Base repository patterns for data access"""

    def __init__(self, session: Session):
        self.session = session


    @abstractmethod
    def create(self, data: Dict[str, Any]) -> Any:
        """create a new recoord"""


    @abstractmethod
    def get_by_id(self, record_id: Any) -> Optional[Any]:
        """Get a record by ID"""


    @abstractmethod
    def update(self, record_id: Any, data: Dict[str, Any]) -> Optional[Any]:
        """Update a record by ID"""


    @abstractmethod
    def delete(self, record_id: Any) -> bool:
        """Delete a record by ID"""


    @abstractmethod
    def list(self, limit: int = 100, offset: int = 0) -> List[Any]:
        """List of records with pagination"""