from sqlalchemy import select, func

from lesson_09.db import engine, subject


def test_add_subject():
    with engine.begin() as connection:
        max_id = connection.execute(
            select(func.max(subject.c.subject_id))
        ).scalar()

        new_id = (max_id or 0) + 1
        title = "Test Subject"

        try:
            connection.execute(
                subject.insert().values(
                    subject_id=new_id,
                    subject_title=title
                )
            )

            result = connection.execute(
                select(subject).where(
                    subject.c.subject_id == new_id
                )
            ).mappings().first()

            assert result is not None
            assert result["subject_title"] == title

        finally:
            connection.execute(
                subject.delete().where(
                    subject.c.subject_id == new_id,
                    subject.c.subject_title == title
                )
            )


def test_update_subject():
    with engine.begin() as connection:
        max_id = connection.execute(
            select(func.max(subject.c.subject_id))
        ).scalar()

        new_id = (max_id or 0) + 1
        old_title = "Test Subject Old"
        new_title = "Test Subject Updated"

        try:
            connection.execute(
                subject.insert().values(
                    subject_id=new_id,
                    subject_title=old_title
                )
            )

            connection.execute(
                subject.update()
                .where(subject.c.subject_id == new_id)
                .values(subject_title=new_title)
            )

            result = connection.execute(
                select(subject).where(
                    subject.c.subject_id == new_id
                )
            ).mappings().first()

            assert result is not None
            assert result["subject_title"] == new_title

        finally:
            connection.execute(
                subject.delete().where(
                    subject.c.subject_id == new_id,
                    subject.c.subject_title.in_(
                        [old_title, new_title]
                    )
                )
            )


def test_delete_subject():
    with engine.begin() as connection:
        max_id = connection.execute(
            select(func.max(subject.c.subject_id))
        ).scalar()

        new_id = (max_id or 0) + 1
        title = "Test Subject Delete"

        try:
            connection.execute(
                subject.insert().values(
                    subject_id=new_id,
                    subject_title=title
                )
            )

            connection.execute(
                subject.delete().where(
                    subject.c.subject_id == new_id
                )
            )

            result = connection.execute(
                select(subject).where(
                    subject.c.subject_id == new_id
                )
            ).first()

            assert result is None

        finally:
            connection.execute(
                subject.delete().where(
                    subject.c.subject_id == new_id,
                    subject.c.subject_title == title
                )
            )
