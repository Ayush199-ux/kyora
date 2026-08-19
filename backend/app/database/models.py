from datetime import datetime

from sqlalchemy import DateTime, JSON, String
from sqlalchemy import DateTime, Float, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column


from app.database.base import Base


class MemoryModel(Base):
    """
    Database representation of a memory.
    """

    __tablename__ = "memories"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )

    user_id: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    entity: Mapped[str] = mapped_column(
    String,
    nullable=False,
    default="user",
    )
    
    attribute: Mapped[str] = mapped_column(
        String,
        nullable=False,
        default="",
    )
    
    value: Mapped[str] = mapped_column(
        String,
        nullable=False,
        default="",
    )

    content: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    category: Mapped[str] = mapped_column(
        String,
        nullable=False,

    )

    importance: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0.5,
    )

    access_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    last_accessed: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
    )

    memory_metadata: Mapped[dict] = mapped_column(
        "metadata",
        JSON,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )


class GraphNodeModel(Base):
    """
    Persistent knowledge graph node.
    """

    __tablename__ = "graph_nodes"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )

    user_id: Mapped[str] = mapped_column(
        String,
        nullable=False,
        default="default",
    )

    label: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    graph_metadata: Mapped[dict] = mapped_column(
        "metadata",
        JSON,
        nullable=False,
        default=dict,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
    )


class GraphEdgeModel(Base):
    """
    Persistent relationship between two graph nodes.
    """

    __tablename__ = "graph_edges"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
    )

    user_id: Mapped[str] = mapped_column(
        String,
        nullable=False,
        default="default",
    )

    source: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    relation: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    target: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    graph_metadata: Mapped[dict] = mapped_column(
        "metadata",
        JSON,
        nullable=False,
        default=dict,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
    )