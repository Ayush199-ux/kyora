from app.database.models import MemoryModel
from app.database.session import SessionLocal
from app.memory.models import Memory
from app.memory.store import BaseMemoryStore
from datetime import datetime


class SupabaseMemoryStore(BaseMemoryStore):
    """
    Stores memories inside Supabase PostgreSQL.
    """

    def store(self, memory: Memory) -> None:

        session = SessionLocal()

        try:
            db_memory = MemoryModel(
                id=memory.id,
                user_id=memory.user_id,
                entity=memory.entity,
                attribute=memory.attribute,
                value=memory.value,
                content=memory.content,
                category=memory.category,
                importance=memory.importance,
                access_count=memory.access_count,
                last_accessed=memory.last_accessed,
                memory_metadata=memory.memory_metadata,
                created_at=memory.created_at,
                updated_at=memory.updated_at,
            )

            session.add(db_memory)

            session.commit()

        finally:
            session.close()

    def update(self,memory: Memory,) -> None:

        session = SessionLocal()

        try:

            db_memory = (
                session.query(MemoryModel)
                .filter_by(id=memory.id)
                .first()
            )

            if db_memory is None:
                return

            db_memory.content = memory.content
            db_memory.entity = memory.entity
            db_memory.attribute = memory.attribute
            db_memory.value = memory.value
            db_memory.category = memory.category
            db_memory.importance = memory.importance
            db_memory.access_count = memory.access_count
            db_memory.last_accessed = memory.last_accessed

            db_memory.memory_metadata = memory.memory_metadata

            db_memory.updated_at = datetime.utcnow()

            session.commit()

        finally:
            session.close()

    def get(self, memory_id: str) -> Memory | None:

        session = SessionLocal()

        try:

            db_memory = (
                session.query(MemoryModel)
                .filter_by(id=memory_id)
                .first()
            )

            if db_memory is None:
                return None

            return Memory(
                id=db_memory.id,
                user_id=db_memory.user_id,
                entity=db_memory.entity,
                attribute=db_memory.attribute,
                value=db_memory.value,
                content=db_memory.content,
                category=db_memory.category,
                importance=db_memory.importance,
                access_count=db_memory.access_count,
                last_accessed=db_memory.last_accessed,
                memory_metadata=db_memory.memory_metadata,
                created_at=db_memory.created_at,
                updated_at=db_memory.updated_at,
            )

        finally:
            session.close()

    def delete(self, memory_id: str) -> bool:

        session = SessionLocal()

        try:

            db_memory = (
                session.query(MemoryModel)
                .filter_by(id=memory_id)
                .first()
            )

            if db_memory is None:
                return False

            session.delete(db_memory)

            session.commit()

            return True

        finally:
            session.close()

    def all(self) -> list[Memory]:

        session = SessionLocal()

        try:

            db_memories = session.query(MemoryModel).all()

            memories = []

            for db_memory in db_memories:

                memories.append(
                    Memory(
                        id=db_memory.id,
                        user_id=db_memory.user_id,
                        entity=db_memory.entity,
                        attribute=db_memory.attribute,
                        value=db_memory.value,
                        content=db_memory.content,
                        category=db_memory.category,
                        importance=db_memory.importance,
                        access_count=db_memory.access_count,
                        last_accessed=db_memory.last_accessed,
                        memory_metadata=db_memory.memory_metadata,
                        created_at=db_memory.created_at,
                        updated_at=db_memory.updated_at,
                    )
                )

            return memories

        finally:
            session.close()