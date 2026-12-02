"""PIPE2D-2050: fiber_profiles_qa_swath, drp_stella's statistics of each swath of a fiberProfiles calibration

drp_qa's fiberProfilesQa task measures a fiberProfiles calibration when it is built, and stores
drp_stella's own statistics (FiberProfile.calculateStatistics) of every swath of every fiber. The
QA dashboard's report on a calibration draws them: each as a histogram and as a map with one cell
per fiber and swath. Keyed as fiber_profiles_qa_fiber, by the collection, the detector and the
calibration, and by the swath. About 250,000 rows per calibration. Version 0.10.0.

Revision ID: 444dffd1356e
Revises: 26b384a2aeac
Create Date: 2026-12-01 18:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '444dffd1356e'
down_revision: Union[str, None] = '26b384a2aeac'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'fiber_profiles_qa_swath',
        sa.Column('collection_name', sa.String(), autoincrement=False, nullable=False,
                  comment='the collection the calibration was measured into, as data_processing_pipe2d has it'),
        sa.Column('camera_name', sa.String(length=2), autoincrement=False, nullable=False,
                  comment='arm and spectrograph, e.g. b1'),
        sa.Column('calib_visit0', sa.Integer(), autoincrement=False, nullable=False,
                  comment='first visit the calibration was built from; -1 when not known'),
        sa.Column('calib_run', sa.String(), autoincrement=False, nullable=False,
                  comment='the Butler RUN the calibration was read from; empty when not known'),
        sa.Column('fiber_id', sa.Integer(), autoincrement=False, nullable=False),
        sa.Column('swath', sa.Integer(), autoincrement=False, nullable=False,
                  comment="the swath's place up the detector, from 0"),
        sa.Column('processing_id', sa.Integer(), nullable=True,
                  comment='the processing that measured the rows; null once it is deleted'),
        sa.Column('pfs_visit_id', sa.Integer(), nullable=True,
                  comment='the visit the calibration was resolved for when it was measured'),
        sa.Column('swath_row', sa.Float(precision=53), nullable=True,
                  comment='the detector row at the middle of the swath [pixels]'),
        sa.Column('centroid', sa.Float(precision=53), nullable=True,
                  comment='center of the profile, from the trace center [pixels]'),
        sa.Column('width', sa.Float(precision=53), nullable=True,
                  comment='root of the second moment of the profile [pixels]'),
        sa.Column('profile_min', sa.Float(precision=53), nullable=True,
                  comment='lowest value of the profile'),
        sa.Column('profile_max', sa.Float(precision=53), nullable=True,
                  comment='highest value of the profile'),
        sa.Column('skew', sa.Float(precision=53), nullable=True,
                  comment='third moment of the profile, in units of the width'),
        sa.Column('r90', sa.Float(precision=53), nullable=True,
                  comment='half-width holding 90% of the light [pixels]'),
        sa.Column('wing_frac', sa.Float(precision=53), nullable=True,
                  comment='fraction of the light more than 3 pixels from the center'),
        sa.Column('variation', sa.Float(precision=53), nullable=True,
                  comment="RMS departure of the swath's profile from the mean of the fiber's swaths"),
        sa.ForeignKeyConstraint(['processing_id'], ['data_processing_pipe2d.processing_id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['pfs_visit_id'], ['pfs_visit.pfs_visit_id']),
        sa.PrimaryKeyConstraint('collection_name', 'camera_name', 'calib_visit0', 'calib_run', 'fiber_id', 'swath'),
    )


def downgrade() -> None:
    op.drop_table('fiber_profiles_qa_swath')
