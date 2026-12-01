"""PIPE2D-2039: fiber_profiles_qa and fiber_profiles_qa_fiber, the fiberProfiles calibration in force

drp_qa's fiberProfilesQa task measures, on each quartz, the fiberProfiles calibration the image
is reduced with. fiber_profiles_qa holds the detector metrics per image, long format, with the
calibration they are of (calib_visit0, calib_run). fiber_profiles_qa_fiber holds one row per
fiber, keyed by the collection, the detector and the calibration and not by the image: every
quartz of a run measures the same calibration, so a collection keeps its rows once. Version 0.9.0.

Revision ID: 26b384a2aeac
Revises: b2d4f6a8c019
Create Date: 2026-12-01 12:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '26b384a2aeac'
down_revision: Union[str, None] = 'b2d4f6a8c019'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'fiber_profiles_qa',
        sa.Column('processing_id', sa.Integer(), autoincrement=False, nullable=False),
        sa.Column('pfs_visit_id', sa.Integer(), autoincrement=False, nullable=False),
        sa.Column('camera_name', sa.String(length=2), autoincrement=False, nullable=False,
                  comment='arm and spectrograph, e.g. b1'),
        sa.Column('metric', sa.String(), autoincrement=False, nullable=False,
                  comment='nProfiles, nMissing, nPlaceholder, nReplaced, nUnmeasured, medProfileFwhm, medWingFrac, medVariation, maxWingExcess, maxWingExcessReplaced, maxAbsFwhmExcess, minProfileValue'),
        sa.Column('value', sa.Float(precision=53), nullable=True, comment='double precision: the gate reads it'),
        sa.Column('calib_visit0', sa.Integer(), nullable=True,
                  comment='first visit the calibration was built from; -1 when not known'),
        sa.Column('calib_run', sa.String(), nullable=True, comment='the Butler RUN the calibration was read from'),
        sa.ForeignKeyConstraint(['processing_id'], ['data_processing_pipe2d.processing_id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['pfs_visit_id'], ['pfs_visit.pfs_visit_id']),
        sa.PrimaryKeyConstraint('processing_id', 'pfs_visit_id', 'camera_name', 'metric'),
    )
    op.create_index(op.f('ix_fiber_profiles_qa_pfs_visit_id'), 'fiber_profiles_qa', ['pfs_visit_id'], unique=False)
    op.create_table(
        'fiber_profiles_qa_fiber',
        sa.Column('collection_name', sa.String(), autoincrement=False, nullable=False,
                  comment='the collection whose quartzes measured the rows, as data_processing_pipe2d has it'),
        sa.Column('camera_name', sa.String(length=2), autoincrement=False, nullable=False,
                  comment='arm and spectrograph, e.g. b1'),
        sa.Column('calib_visit0', sa.Integer(), autoincrement=False, nullable=False,
                  comment='first visit the calibration was built from; -1 when not known'),
        sa.Column('calib_run', sa.String(), autoincrement=False, nullable=False,
                  comment='the Butler RUN the calibration was read from; empty when not known'),
        sa.Column('fiber_id', sa.Integer(), autoincrement=False, nullable=False),
        sa.Column('processing_id', sa.Integer(), nullable=True,
                  comment='the processing that measured the rows; null once it is deleted'),
        sa.Column('pfs_visit_id', sa.Integer(), nullable=True, comment='the quartz the rows were measured on'),
        sa.Column('calib_obs_date', sa.DateTime(), nullable=True, comment="the calibration's observation date"),
        sa.Column('n_swath', sa.Integer(), nullable=True, comment='swaths the profile has'),
        sa.Column('n_measured', sa.Integer(), nullable=True, comment='swaths that could be measured'),
        sa.Column('fwhm', sa.Float(precision=53), nullable=True,
                  comment='width at half maximum, median over the swaths [pixels]'),
        sa.Column('fwhm_range', sa.Float(precision=53), nullable=True,
                  comment='range of the width over the swaths [pixels]'),
        sa.Column('centroid', sa.Float(precision=53), nullable=True,
                  comment='offset of the core from the trace center [pixels]'),
        sa.Column('wing_frac', sa.Float(precision=53), nullable=True,
                  comment="fraction of the profile's light 4 pixels or more from the center"),
        sa.Column('wing_max', sa.Float(precision=53), nullable=True,
                  comment='highest value 4 pixels or more from the center, as a fraction of the peak'),
        sa.Column('minimum', sa.Float(precision=53), nullable=True, comment='lowest value, as a fraction of the peak'),
        sa.Column('variation', sa.Float(precision=53), nullable=True,
                  comment="largest departure of a swath from the mean of the fiber's swaths, as a fraction of its peak"),
        sa.Column('masked_frac', sa.Float(precision=53), nullable=True,
                  comment='fraction of the samples masked or not finite'),
        sa.Column('placeholder', sa.Boolean(), nullable=True, comment='the Gaussian stored for a fiber with no light'),
        sa.Column('wing_excess', sa.Float(precision=53), nullable=True,
                  comment='wing_frac minus its median over the measured slit neighbors'),
        sa.Column('fwhm_excess', sa.Float(precision=53), nullable=True,
                  comment='fwhm minus its median over the measured slit neighbors'),
        sa.Column('replaced', sa.Boolean(), nullable=True,
                  comment="the profile is the mean of nearby fibers' profiles, not a measurement"),
        sa.Column('donors', sa.String(), nullable=True,
                  comment='those fibers, space-separated; empty for a measured profile'),
        sa.ForeignKeyConstraint(['processing_id'], ['data_processing_pipe2d.processing_id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['pfs_visit_id'], ['pfs_visit.pfs_visit_id']),
        sa.PrimaryKeyConstraint('collection_name', 'camera_name', 'calib_visit0', 'calib_run', 'fiber_id'),
    )


def downgrade() -> None:
    op.drop_table('fiber_profiles_qa_fiber')
    op.drop_index(op.f('ix_fiber_profiles_qa_pfs_visit_id'), table_name='fiber_profiles_qa')
    op.drop_table('fiber_profiles_qa')
