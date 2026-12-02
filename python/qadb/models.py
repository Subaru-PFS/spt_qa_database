from sqlalchemy import create_engine
from sqlalchemy import Column, BigInteger, Integer, String, ForeignKey, DateTime, Boolean, REAL, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, backref
from sqlalchemy import UniqueConstraint, ForeignKeyConstraint

Base = declarative_base()


class test(Base):
    __tablename__ = 'test'

    test_id = Column(Integer, primary_key=True,
                     unique=True, autoincrement=True)
    test_val1 = Column(Integer, comment='test_val1')
    test_val2 = Column(REAL, comment='test_val2')
    test_val3 = Column(String, comment='test_val3')
    test_val4 = Column(DateTime, comment='test_val4')

    def __init__(self, test_val1, test_val2, test_val3, test_val4):
        self.test_val1 = test_val1
        self.test_val2 = test_val2
        self.test_val3 = test_val3
        self.test_val4 = test_val4


class pfs_visit(Base):
    '''Tracks the Gen2 visit identifier.
    This is the fundamental identifier for all instrument exposures (MCS, AGC, SPS)
    <<<<< copied from opDB models.py >>>>>
    '''
    __tablename__ = 'pfs_visit'

    pfs_visit_id = Column(Integer, primary_key=True,
                          unique=True, autoincrement=False)
    pfs_visit_description = Column(String)
    pfs_design_id = Column(BigInteger)
    issued_at = Column(DateTime, comment='Issued time [YYYY-MM-DDThh:mm:ss]')

    def __init__(self, pfs_visit_id, pfs_visit_description, pfs_design_id, issued_at):
        self.pfs_visit_id = pfs_visit_id
        self.pfs_visit_description = pfs_visit_description
        self.pfs_design_id = pfs_design_id
        self.issued_at = issued_at


class seeing(Base):
    '''Statistics of seeing during a single SpS exposure
    '''
    __tablename__ = 'seeing'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    seeing_mean = Column(REAL, comment='seeing FWHM mean (arcsec.)')
    seeing_median = Column(REAL, comment='seeing FWHM median (arcsec.)')
    seeing_sigma = Column(REAL, comment='seeing FWHM sigma (arcsec.)')
    wavelength_ref = Column(REAL,
                            comment='the reference wavelength to measure the seeing (nm)')

    def __init__(self,
                 pfs_visit_id,
                 seeing_mean,
                 seeing_median,
                 seeing_sigma,
                 wavelength_ref,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.seeing_mean = seeing_mean
        self.seeing_median = seeing_median
        self.seeing_sigma = seeing_sigma
        self.wavelength_ref = wavelength_ref


class seeing_agc_exposure(Base):
    '''Statistics of seeing during a single AGC exposure
    '''
    __tablename__ = 'seeing_agc_exposure'
    __table_args__ = (UniqueConstraint('pfs_visit_id', 'agc_exposure_id'), {})

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, autoincrement=False)
    agc_exposure_id = Column(Integer, autoincrement=False)
    seeing_mean = Column(REAL, comment='seeing FWHM mean (arcsec.)')
    seeing_median = Column(REAL, comment='seeing FWHM median (arcsec.)')
    seeing_sigma = Column(REAL, comment='seeing FWHM sigma (arcsec.)')
    wavelength_ref = Column(
        REAL, comment='the reference wavelength to measure the seeing (nm)')
    taken_at = Column(
        DateTime, comment='The time at which the exposure was taken [YYYY-MM-DDThh-mm-sss]')

    def __init__(self,
                 pfs_visit_id,
                 agc_exposure_id,
                 seeing_mean,
                 seeing_median,
                 seeing_sigma,
                 wavelength_ref,
                 taken_at,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.agc_exposure_id = agc_exposure_id
        self.seeing_mean = seeing_mean
        self.seeing_median = seeing_median
        self.seeing_sigma = seeing_sigma
        self.wavelength_ref = wavelength_ref
        self.taken_at = taken_at


class transparency(Base):
    '''Statistics of transparency during a single SpS exposure
    '''
    __tablename__ = 'transparency'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    transparency_mean = Column(REAL, comment='transparency mean')
    transparency_median = Column(REAL, comment='transparency median')
    transparency_sigma = Column(REAL, comment='transparency sigma')
    wavelength_ref = Column(REAL,
                            comment='the reference wavelength to measure the transparency (nm)')

    def __init__(self,
                 pfs_visit_id,
                 transparency_mean,
                 transparency_median,
                 transparency_sigma,
                 wavelength_ref,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.transparency_mean = transparency_mean
        self.transparency_median = transparency_median
        self.transparency_sigma = transparency_sigma
        self.wavelength_ref = wavelength_ref


class transparency_agc_exposure(Base):
    '''Statistics of transparency during a single AGC exposure
    '''
    __tablename__ = 'transparency_agc_exposure'
    __table_args__ = (UniqueConstraint('pfs_visit_id', 'agc_exposure_id'), {})

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, autoincrement=False)
    agc_exposure_id = Column(Integer,
                             primary_key=True, autoincrement=False)
    transparency_mean = Column(REAL, comment='transparency mean')
    transparency_median = Column(REAL, comment='transparency median')
    transparency_sigma = Column(REAL, comment='transparency sigma')
    wavelength_ref = Column(REAL,
                            comment='the reference wavelength to measure the transparency (nm)')
    taken_at = Column(
        DateTime, comment='The time at which the exposure was taken [YYYY-MM-DDThh-mm-sss]')

    def __init__(self,
                 pfs_visit_id,
                 agc_exposure_id,
                 transparency_mean,
                 transparency_median,
                 transparency_sigma,
                 wavelength_ref,
                 taken_at,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.agc_exposure_id = agc_exposure_id
        self.transparency_mean = transparency_mean
        self.transparency_median = transparency_median
        self.transparency_sigma = transparency_sigma
        self.wavelength_ref = wavelength_ref
        self.taken_at = taken_at


class throughput(Base):
    '''Total throughput for the visit
    '''
    __tablename__ = 'throughput'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    throughput_b_mean = Column(
        REAL, comment='the total throughput in b-arm (mean)')
    throughput_b_median = Column(
        REAL, comment='the total throughput in b-arm (median)')
    throughput_b_sigma = Column(
        REAL, comment='the total throughput in b-arm (sigma)')
    wavelength_ref_b = Column(
        REAL, comment='the reference wavelength to measure the total throughput (nm)')
    throughput_r_mean = Column(
        REAL, comment='the total throughput in r-arm (mean)')
    throughput_r_median = Column(
        REAL, comment='the total throughput in r-arm (median)')
    throughput_r_sigma = Column(
        REAL, comment='the total throughput in r-arm (sigma)')
    wavelength_ref_r = Column(
        REAL, comment='the reference wavelength to measure the total throughput (nm)')
    throughput_n_mean = Column(
        REAL, comment='the total throughput in n-arm (mean)')
    throughput_n_median = Column(
        REAL, comment='the total throughput in n-arm (median)')
    throughput_n_sigma = Column(
        REAL, comment='the total throughput in n-arm (sigma)')
    wavelength_ref_n = Column(
        REAL, comment='the reference wavelength to measure the total throughput (nm)')
    throughput_m_mean = Column(
        REAL, comment='the total throughput in m-arm (mean)')
    throughput_m_median = Column(
        REAL, comment='the total throughput in m-arm (median)')
    throughput_m_sigma = Column(
        REAL, comment='the total throughput in m-arm (sigma)')
    wavelength_ref_m = Column(
        REAL, comment='the reference wavelength to measure the total throughput (nm)')

    def __init__(self,
                 pfs_visit_id,
                 throughput_b_mean,
                 throughput_b_median,
                 throughput_b_sigma,
                 wavelength_ref_b,
                 throughput_r_mean,
                 throughput_r_median,
                 throughput_r_sigma,
                 wavelength_ref_r,
                 throughput_n_mean,
                 throughput_n_median,
                 throughput_n_sigma,
                 wavelength_ref_n,
                 throughput_m_mean,
                 throughput_m_median,
                 throughput_m_sigma,
                 wavelength_ref_m,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.throughput_b_mean = throughput_b_mean
        self.throughput_b_median = throughput_b_median
        self.throughput_b_sigma = throughput_b_sigma
        self.wavelength_ref_b = wavelength_ref_b
        self.throughput_r_mean = throughput_r_mean
        self.throughput_r_median = throughput_r_median
        self.throughput_r_sigma = throughput_r_sigma
        self.wavelength_ref_r = wavelength_ref_r
        self.throughput_n_mean = throughput_n_mean
        self.throughput_n_median = throughput_n_median
        self.throughput_n_sigma = throughput_n_sigma
        self.wavelength_ref_n = wavelength_ref_n
        self.throughput_m_mean = throughput_m_mean
        self.throughput_m_median = throughput_m_median
        self.throughput_m_sigma = throughput_m_sigma
        self.wavelength_ref_m = wavelength_ref_m


class noise(Base):
    '''Background noise level for the visit
    '''
    __tablename__ = 'noise'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    noise_b_mean = Column(
        REAL, comment='the background noise in b-arm in electron/pix (mean)')
    noise_b_median = Column(
        REAL, comment='the background noise in b-arm electron/pix (median)')
    noise_b_sigma = Column(
        REAL, comment='the background noise in b-arm electron/pix? (sigma)')
    wavelength_ref_b = Column(
        REAL, comment='the reference wavelength to measure the sky background noise in b-arm (nm)')
    noise_r_mean = Column(
        REAL, comment='the background noise in r-arm in electron/pix (mean)')
    noise_r_median = Column(
        REAL, comment='the background noise in r-arm electron/pix (median)')
    noise_r_sigma = Column(
        REAL, comment='the background noise in r-arm electron/pix? (sigma)')
    wavelength_ref_r = Column(
        REAL, comment='the reference wavelength to measure the sky background noise in r-arm (nm)')
    noise_n_mean = Column(
        REAL, comment='the background noise in n-arm in electron/pix (mean)')
    noise_n_median = Column(
        REAL, comment='the background noise in n-arm electron/pix (median)')
    noise_n_sigma = Column(
        REAL, comment='the background noise in n-arm electron/pix? (sigma)')
    wavelength_ref_n = Column(
        REAL, comment='the reference wavelength to measure the sky background noise in n-arm (nm)')
    noise_m_mean = Column(
        REAL, comment='the background noise in m-arm in electron/pix (mean)')
    noise_m_median = Column(
        REAL, comment='the background noise in m-arm electron/pix (median)')
    noise_m_sigma = Column(
        REAL, comment='the background noise in m-arm electron/pix? (sigma)')
    wavelength_ref_m = Column(
        REAL, comment='the reference wavelength to measure the sky background noise in m-arm (nm)')

    def __init__(self,
                 pfs_visit_id,
                 noise_b_mean,
                 noise_b_median,
                 noise_b_sigma,
                 wavelength_ref_b,
                 noise_r_mean,
                 noise_r_median,
                 noise_r_sigma,
                 wavelength_ref_r,
                 noise_n_mean,
                 noise_n_median,
                 noise_n_sigma,
                 wavelength_ref_n,
                 noise_m_mean,
                 noise_m_median,
                 noise_m_sigma,
                 wavelength_ref_m,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.noise_b_mean = noise_b_mean
        self.noise_b_median = noise_b_median
        self.noise_b_sigma = noise_b_sigma
        self.wavelength_ref_b = wavelength_ref_b
        self.noise_r_mean = noise_r_mean
        self.noise_r_median = noise_r_median
        self.noise_r_sigma = noise_r_sigma
        self.wavelength_ref_r = wavelength_ref_r
        self.noise_n_mean = noise_n_mean
        self.noise_n_median = noise_n_median
        self.noise_n_sigma = noise_n_sigma
        self.wavelength_ref_n = wavelength_ref_n
        self.noise_m_mean = noise_m_mean
        self.noise_m_median = noise_m_median
        self.noise_m_sigma = noise_m_sigma
        self.wavelength_ref_m = wavelength_ref_m


class moon(Base):
    '''Information on the moon for the visit
    '''
    __tablename__ = 'moon'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    moon_phase = Column(REAL, comment='moon phase')
    moon_alt = Column(REAL, comment='moon altitude (deg.)')
    moon_sep = Column(REAL, comment='moon separation to the pointing (deg.)')

    def __init__(self,
                 pfs_visit_id,
                 moon_phase,
                 moon_alt,
                 moon_sep,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.moon_phase = moon_phase
        self.moon_alt = moon_alt
        self.moon_sep = moon_sep


class sky(Base):
    '''Information on the sky background level for the visit
    '''
    __tablename__ = 'sky'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    sky_background_b_mean = Column(
        REAL, comment='the mean sky background level in b-arm averaged over the FoV/fibers (counts)')
    sky_background_b_median = Column(
        REAL, comment='the median sky background level in b-arm averaged over the FoV/fibers (counts)')
    sky_background_b_sigma = Column(
        REAL, comment='the sigma of the sky background level in b-arm (counts)')
    wavelength_ref_b = Column(
        REAL, comment='the reference wavelength to measure the sky background level in b-arm (nm)')
    sky_background_r_mean = Column(
        REAL, comment='the mean sky background level in r-arm averaged over the FoV/fibers (counts)')
    sky_background_r_median = Column(
        REAL, comment='the median sky background level in r-arm averaged over the FoV/fibers (counts)')
    sky_background_r_sigma = Column(
        REAL, comment='the sigma of the sky background level in r-arm (counts)')
    wavelength_ref_r = Column(
        REAL, comment='the reference wavelength to measure the sky background level in r-arm (nm)')
    sky_background_n_mean = Column(
        REAL, comment='the mean sky background level in n-arm averaged over the FoV/fibers (counts)')
    sky_background_n_median = Column(
        REAL, comment='the median sky background level in n-arm averaged over the FoV/fibers (counts)')
    sky_background_n_sigma = Column(
        REAL, comment='the sigma of the sky background level in n-arm (counts)')
    wavelength_ref_n = Column(
        REAL, comment='the reference wavelength to measure the sky background level in n-arm (nm)')
    sky_background_m_mean = Column(
        REAL, comment='the mean sky background level in m-arm averaged over the FoV/fibers (counts)')
    sky_background_m_median = Column(
        REAL, comment='the median sky background level in m-arm averaged over the FoV/fibers (counts)')
    sky_background_m_sigma = Column(
        REAL, comment='the sigma of the sky background level in m-arm (counts)')
    wavelength_ref_m = Column(
        REAL, comment='the reference wavelength to measure the sky background level in m-arm (nm)')
    agc_background_mean = Column(
        REAL, comment='the mean agc image background level averaged over the FoV/fibers (counts)')
    agc_background_median = Column(
        REAL, comment='the median agc image background level averaged over the FoV/fibers (counts)')
    agc_background_sigma = Column(
        REAL, comment='the sigma of the agc image background level (counts)')

    def __init__(self,
                 pfs_visit_id,
                 sky_background_b_mean,
                 sky_background_b_median,
                 sky_background_b_sigma,
                 wavelength_ref_b,
                 sky_background_r_mean,
                 sky_background_r_median,
                 sky_background_r_sigma,
                 wavelength_ref_r,
                 sky_background_n_mean,
                 sky_background_n_median,
                 sky_background_n_sigma,
                 wavelength_ref_n,
                 sky_background_m_mean,
                 sky_background_m_median,
                 sky_background_m_sigma,
                 wavelength_ref_m,
                 agc_background_mean,
                 agc_background_median,
                 agc_background_sigma,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.sky_background_b_mean = sky_background_b_mean
        self.sky_background_b_median = sky_background_b_median
        self.sky_background_b_sigma = sky_background_b_sigma
        self.wavelength_ref_b = wavelength_ref_b
        self.sky_background_r_mean = sky_background_r_mean
        self.sky_background_r_median = sky_background_r_median
        self.sky_background_r_sigma = sky_background_r_sigma
        self.wavelength_ref_r = wavelength_ref_r
        self.sky_background_n_mean = sky_background_n_mean
        self.sky_background_n_median = sky_background_n_median
        self.sky_background_n_sigma = sky_background_n_sigma
        self.wavelength_ref_n = wavelength_ref_n
        self.sky_background_m_mean = sky_background_m_mean
        self.sky_background_m_median = sky_background_m_median
        self.sky_background_m_sigma = sky_background_m_sigma
        self.wavelength_ref_m = wavelength_ref_m
        self.agc_background_mean = agc_background_mean
        self.agc_background_median = agc_background_median
        self.agc_background_sigma = agc_background_sigma


class telescope(Base):
    '''Information on the telescope status
    '''
    __tablename__ = 'telescope'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    azimuth = Column(
        REAL, comment='the average telescope azimuth during the exposure (deg.)')
    altitude = Column(
        REAL, comment='the average telescope altitude during the exposure (deg.)')
    airmass = Column(
        REAL, comment='the average airmass during the exposure')

    def __init__(self,
                 pfs_visit_id,
                 azimuth,
                 altitude,
                 airmass,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.azimuth = azimuth
        self.altitude = altitude
        self.airmass = airmass


class cobra_convergence(Base):
    '''Quality of the cobra convergence for the visit
    '''
    __tablename__ = 'cobra_convergence'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    number_converged = Column(
        Integer, comment='the number of converged targets within the threshold')
    residual_mean = Column(REAL,
                           comment='the mean residual of fiber configuration (um)')
    residual_median = Column(REAL,
                             comment='the median residual of fiber configuration (um)')
    residual_sigma = Column(REAL,
                            comment='the sigma of the residual of fiber configuration (um)')

    def __init__(self,
                 pfs_visit_id,
                 number_converged,
                 residual_mean,
                 residual_median,
                 residual_sigma,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.number_converged = number_converged
        self.residual_mean = residual_mean
        self.residual_median = residual_median
        self.residual_sigma = residual_sigma


class guide_offset(Base):
    '''Statistics of the AGC guide errors during the exposure
    '''
    __tablename__ = 'guide_offset'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    number_guide_stars = Column(
        Integer, comment='the number of guide targets used')
    offset_mean = Column(REAL,
                         comment='the mean guide offset during the exposure (arcsec)')
    offset_median = Column(REAL,
                           comment='the median guide offset during the exposure (arcsec)')
    offset_sigma = Column(REAL,
                          comment='the sigma of the guide offset during the exposure (arcsec)')

    def __init__(self,
                 pfs_visit_id,
                 number_guide_stars,
                 offset_mean,
                 offset_median,
                 offset_sigma,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.number_guide_stars = number_guide_stars
        self.offset_mean = offset_mean
        self.offset_median = offset_median
        self.offset_sigma = offset_sigma


class exposure_time(Base):
    '''Information on the exposure_time for the visit
    '''
    __tablename__ = 'exposure_time'

    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True, unique=True, autoincrement=False)
    nominal_exposure_time = Column(
        REAL, comment='the nominal exposure time (sec.)')
    effective_exposure_time_b = Column(REAL,
                                       comment='the effective exposure time inferred with the observed condition in b-arm (sec.)')
    effective_exposure_time_r = Column(REAL,
                                       comment='the effective exposure time inferred with the observed condition in r-arm (sec.)')
    effective_exposure_time_n = Column(REAL,
                                       comment='the effective exposure time inferred with the observed condition in n-arm (sec.)')
    effective_exposure_time_m = Column(REAL,
                                       comment='the effective exposure time inferred with the observed condition in m-arm (sec.)')

    def __init__(self,
                 pfs_visit_id,
                 nominal_exposure_time,
                 effective_exposure_time_b,
                 effective_exposure_time_r,
                 effective_exposure_time_n,
                 effective_exposure_time_m,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.nominal_exposure_time = nominal_exposure_time
        self.effective_exposure_time_b = effective_exposure_time_b
        self.effective_exposure_time_r = effective_exposure_time_r
        self.effective_exposure_time_n = effective_exposure_time_n
        self.effective_exposure_time_m = effective_exposure_time_m


class onsite_processing_status(Base):
    '''Status of the DRP on-site processing
    '''
    __tablename__ = 'onsite_processing_status'

    pfs_visit_id = Column(Integer,
                          primary_key=True,
                          unique=True,
                          autoincrement=False,
                          comment='PFS visit ID')
    status = Column(Integer,
                    comment='Status of processing (0=in progress, 1=completed successfully, 2=completed but failed)')
    started_at = Column(DateTime,
                        comment='datetime of the processing start')
    updated_at = Column(DateTime,
                        comment='datetime of the status update')

    def __init__(self,
                 pfs_visit_id,
                 status,
                 started_at,
                 updated_at,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.status = status
        self.started_at = started_at
        self.updated_at = updated_at

## DRP QA tables ##


class data_processing_pipe2d(Base):
    '''Information of the pipeline processing
    '''
    __tablename__ = 'data_processing_pipe2d'

    processing_id = Column(Integer,
                           primary_key=True,
                           autoincrement=True,
                           )
    collection_name = Column(String,
                             comment='pipe2d collection name (e.g. PFS/calib/pipe2d-1842/run28/verifyCalib.calibs.20260520a)')
    run_name = Column(String,
                      comment='pipe2d RUN name (e.g. 20260521T061122Z)')
    pipe2d_version = Column(String,
                            comment='pipe2d version (e.g., w.2026.20)')
    drp_qa_version = Column(String,
                            comment='drp_qa version (e.g., w.2026.20)')
    datamodel_version = Column(String,
                               comment='datamodel version of the reduction (e.g., w.2026.40)')
    obs_pfs_version = Column(String,
                             comment='obs_pfs version of the reduction (e.g., w.2026.40)')

    __table_args__ = (
        UniqueConstraint('collection_name', 'run_name',
                         name='uq_collection_run'),
    )

    def __init__(self,
                 collection_name,
                 run_name,
                 pipe2d_version,
                 drp_qa_version,
                 datamodel_version=None,
                 obs_pfs_version=None,
                 ):
        self.collection_name = collection_name
        self.run_name = run_name
        self.pipe2d_version = pipe2d_version
        self.drp_qa_version = drp_qa_version
        self.datamodel_version = datamodel_version
        self.obs_pfs_version = obs_pfs_version


class data_qa(Base):
    '''Information of the pipeline processing
    '''
    __tablename__ = 'data_qa'

    run_id = Column(Integer,
                    primary_key=True,
                    unique=True,
                    autoincrement=True)
    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'))
    pipe2d_version = Column(String,
                            comment='pipe2d version (e.g., w.2025.20)')
    drp_qa_version = Column(String,
                            comment='drp_qa version (e.g., w.2025.20)')
    process_type = Column(String,
                          comment='process_type')
    process_datetime_start = Column(DateTime,
                                    comment='datetime of the processing run start')
    process_datetime_end = Column(DateTime,
                                  comment='datetime of the processing run end')

    def __init__(self,
                 pfs_visit_id,
                 pipe2d_version,
                 drp_qa_version,
                 process_type,
                 process_datetime_start,
                 process_datetime_end,
                 ):
        self.pfs_visit_id = pfs_visit_id
        self.pipe2d_version = pipe2d_version
        self.drp_qa_version = drp_qa_version
        self.process_type = process_type
        self.process_datetime_start = process_datetime_start
        self.process_datetime_end = process_datetime_end


class extraction_qa(Base):
    '''Quality of the extraction for the visit
    '''
    __tablename__ = 'extraction_qa'

    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id'),
                           primary_key=True,
                           autoincrement=False
                           )
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False
                          )
    camera_name = Column(String(2),
                         primary_key=True,
                         autoincrement=False
                         )
    fiber_id = Column(Integer,
                      primary_key=True,
                      autoincrement=False
                      )
    spectrograph = Column(Integer,
                          comment='')
    arm = Column(String(1),
                 comment='')
    xa = Column(REAL,
                comment='')
    pfs_arm_ave = Column(REAL,
                         comment='')
    chi2 = Column(REAL,
                  comment='')
    chi_ave = Column(REAL,
                     comment='')
    chi_med = Column(REAL,
                     comment='')
    chi_std = Column(REAL,
                     comment='')
    chi_at_peak = Column(REAL,
                         comment='')

    def __init__(self,
                 processing_id,
                 pfs_visit_id,
                 camera_name,
                 fiber_id,
                 spectrograph,
                 arm,
                 xa,
                 pfs_arm_ave,
                 chi2,
                 chi_ave,
                 chi_med,
                 chi_std,
                 chi_at_peak,
                 ):
        self.processing_id = processing_id
        self.pfs_visit_id = pfs_visit_id
        self.camera_name = camera_name
        self.fiber_id = fiber_id
        self.spectrograph = spectrograph
        self.arm = arm
        self.xa = xa
        self.pfs_arm_ave = pfs_arm_ave
        self.chi2 = chi2
        self.chi_ave = chi_ave
        self.chi_med = chi_med
        self.chi_std = chi_std
        self.chi_at_peak = chi_at_peak


class sky_subtraction_qa_sa(Base):
    '''Summary of the quality of the sky subtraction for each visit (QA to detect significant over/under subtraction)
    '''
    __tablename__ = 'sky_subtraction_qa_sa'

    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id'),
                           primary_key=True,
                           autoincrement=False
                           )
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False
                          )
    number_of_sky_fibers = Column(Integer,
                                  comment='the number of sky fibers to make the sky model')
    skysub_median_avg = Column(REAL,
                               comment='TBW')
    skysub_median_under = Column(REAL,
                                 comment='TBW')
    skysub_median_over = Column(REAL,
                                comment='TBW')
    skysub_median_abs = Column(REAL,
                               comment='TBW')
    skysub_continuum_flux_fit_median = Column(REAL,
                                              comment='the median of residual of sky-subtracted sky spectra (electrons/nm)')
    skysub_continuum_sky_fit_median = Column(REAL,
                                             comment='the median of sky spectra (electrons/nm)')

    def __init__(self,
                 processing_id,
                 pfs_visit_id,
                 number_of_sky_fibers,
                 skysub_median_avg,
                 skysub_median_under,
                 skysub_median_over,
                 skysub_median_abs,
                 skysub_continuum_flux_fit_median,
                 skysub_continuum_sky_fit_median,
                 ):
        self.processing_id = processing_id
        self.pfs_visit_id = pfs_visit_id
        self.number_of_sky_fibers = number_of_sky_fibers
        self.skysub_median_avg = skysub_median_avg
        self.skysub_median_under = skysub_median_under
        self.skysub_median_over = skysub_median_over
        self.skysub_median_abs = skysub_median_abs
        self.skysub_continuum_flux_fit_median = skysub_continuum_flux_fit_median
        self.skysub_continuum_sky_fit_median = skysub_continuum_sky_fit_median


class sky_subtraction_qa_sa_continuum(Base):
    '''Quality of the sky subtraction (continuum) for each visit and fiberId (QA to detect significant over/under subtraction)
    '''
    __tablename__ = 'sky_subtraction_qa_sa_continuum'
    __table_args__ = (ForeignKeyConstraint(['processing_id', 'pfs_visit_id'], [
                                           'sky_subtraction_qa_sa.processing_id', 'sky_subtraction_qa_sa.pfs_visit_id']),
                      {})

    processing_id = Column(Integer,
                           primary_key=True,
                           autoincrement=False
                           )
    pfs_visit_id = Column(Integer,
                          primary_key=True,
                          autoincrement=False
                          )
    fiber_id = Column(Integer,
                      primary_key=True,
                      autoincrement=False
                      )
    continuum_residual_fit = Column(REAL,
                                    comment='the median of residual of sky-subtracted sky spectra (electrons/nm)')
    continuum_sky_fit = Column(REAL,
                               comment='the median of sky spectra (electrons/nm)')

    def __init__(self,
                 processing_id,
                 pfs_visit_id,
                 fiber_id,
                 continuum_residual_fit,
                 continuum_sky_fit,
                 ):
        self.processing_id = processing_id
        self.pfs_visit_id = pfs_visit_id
        self.fiber_id = fiber_id
        self.continuum_residual_fit = continuum_residual_fit
        self.continuum_sky_fit = continuum_sky_fit


class sky_subtraction_qa_sa_line(Base):
    '''Quality of the sky subtraction (lines) for each visit and fiberId (QA to detect significant over/under subtraction)
    '''
    __tablename__ = 'sky_subtraction_qa_sa_line'
    __table_args__ = (ForeignKeyConstraint(['processing_id', 'pfs_visit_id'], [
                                           'sky_subtraction_qa_sa.processing_id', 'sky_subtraction_qa_sa.pfs_visit_id']),
                      {})

    processing_id = Column(Integer,
                           primary_key=True,
                           autoincrement=False
                           )
    pfs_visit_id = Column(Integer,
                          primary_key=True,
                          autoincrement=False
                          )
    fiber_id = Column(Integer,
                      primary_key=True,
                      autoincrement=False
                      )
    subtype = Column(String,
                     primary_key=True,
                     autoincrement=False,
                     comment='subtype of evaluation (avg/under/over/abs)')
    flux_to_sky = Column(REAL,
                         comment='the ratio between residual and sky flux (percent)')
    sky_lines_num = Column(Integer,
                           comment='the number of sky lines used')

    def __init__(self,
                 processing_id,
                 pfs_visit_id,
                 fiber_id,
                 subtype,
                 flux_to_sky,
                 sky_lines_num,
                 ):
        self.processing_id = processing_id
        self.pfs_visit_id = pfs_visit_id
        self.fiber_id = fiber_id
        self.subtype = subtype
        self.flux_to_sky = flux_to_sky
        self.sky_lines_num = sky_lines_num


class flux_cal_qa(Base):
    '''Quality of the flux calibration for the visit
    '''
    __tablename__ = 'flux_cal_qa'

    processing_id = Column(Integer, ForeignKey('data_processing_pipe2d.processing_id'),
                           primary_key=True,
                           autoincrement=False
                           )
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False
                          )
    number_of_flux_standards = Column(Integer,
                                      comment='the number of flux standard stars to calculate the vector')
    merged_filter = Column(String,
                           comment='TBD')
    merged_median = Column(REAL,
                           comment='TBD')
    merged_sigma = Column(REAL,
                          comment='TBD')
    merged_sn_median = Column(REAL,
                              comment='TBD')
    merged_sn_sigma = Column(REAL,
                             comment='TBD')
    imag_median = Column(REAL,
                         comment='TBD')
    imag_sigma = Column(REAL,
                        comment='TBD')
    merged_color_filters = Column(String,
                                  comment='TBD')
    merged_color_median = Column(REAL,
                                 comment='TBD')
    merged_color_sigma = Column(REAL,
                                comment='TBD')
    single_median = Column(REAL,
                           comment='TBD')
    single_sigma = Column(REAL,
                          comment='TBD')
    single_color_median = Column(REAL,
                                 comment='TBD')
    single_color_sigma = Column(REAL,
                                comment='TBD')
    stellar_sequence_sigma_gri = Column(REAL,
                                        comment='TBD')
    stellar_sequence_sigma_riz = Column(REAL,
                                        comment='TBD')
    stellar_sequence_sigma_izy = Column(REAL,
                                        comment='TBD')

    def __init__(self,
                 processing_id,
                 pfs_visit_id,
                 number_of_flux_standards,
                 merged_filter,
                 merged_median,
                 merged_sigma,
                 merged_sn_median,
                 merged_sn_sigma,
                 imag_median,
                 imag_sigma,
                 merged_color_filters,
                 merged_color_median,
                 merged_color_sigma,
                 single_median,
                 single_sigma,
                 single_color_median,
                 single_color_sigma,
                 stellar_sequence_sigma_gri,
                 stellar_sequence_sigma_riz,
                 stellar_sequence_sigma_izy,
                 ):
        self.processing_id = processing_id
        self.pfs_visit_id = pfs_visit_id
        self.number_of_flux_standards = number_of_flux_standards
        self.merged_filter = merged_filter
        self.merged_median = merged_median
        self.merged_sigma = merged_sigma
        self.merged_sn_median = merged_sn_median
        self.merged_sn_sigma = merged_sn_sigma
        self.imag_median = imag_median
        self.imag_sigma = imag_sigma
        self.merged_color_filters = merged_color_filters
        self.merged_color_median = merged_color_median
        self.merged_color_sigma = merged_color_sigma
        self.single_median = single_median
        self.single_sigma = single_sigma
        self.single_color_median = single_color_median
        self.single_color_sigma = single_color_sigma
        self.stellar_sequence_sigma_gri = stellar_sequence_sigma_gri
        self.stellar_sequence_sigma_riz = stellar_sequence_sigma_riz
        self.stellar_sequence_sigma_izy = stellar_sequence_sigma_izy


## Per-image gate (PIPE2D-1385) ##
#
# drp_qa's imageQualityQa and dmLineResiduals tasks write one table per detector
# image to the Butler; pfs.drp.qa.qadb loads them here, keyed by the processing
# (collection and Butler RUN), the visit and the camera (e.g. 'b1'). Loading is
# idempotent: the same image loaded again replaces its rows.


class image_quality_qa(Base):
    '''imageQualityQa numbers per detector image (the Butler's iqQaMetrics); the verdict is in qa_gate
    '''
    __tablename__ = 'image_quality_qa'

    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id', ondelete='CASCADE'),
                           primary_key=True,
                           autoincrement=False)
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False,
                          index=True)
    camera_name = Column(String(2),
                         primary_key=True,
                         autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    spectrograph = Column(Integer)
    arm = Column(String(1))
    obs_type = Column(String,
                      comment='the kind of frame as imageQualityQa records it, e.g. arc, trace, science, allsky, twilight or dark; the raw sequence type is seq_type')
    seq_name = Column(String,
                      comment='W_SEQNAM')
    seq_type = Column(String,
                      comment="the raw sequence type (W_SEQTYP; the opdb's iic_sequence.sequence_type), e.g. scienceArc, darks, fiberProfiles")
    illumination = Column(String,
                          comment='full (PFI fibers) or iis (the engineering fibers lit by the IIS)')
    lamps = Column(String,
                   comment='the lamps the header says were lit, as obs_pfs getLamps names them, sorted and joined with +, e.g. HgAr+Ne; empty when none')
    trace_only = Column(Boolean,
                        comment='FWHM read from the fiberProfiles calibration, not measured')
    med_fwhm = Column(Float(precision=53), comment='median FWHM [pix]; double precision: the gate reads it')
    med_dx_center = Column(Float(precision=53),
                           comment='median spatial offset from detectorMap_calib [pix]; double precision: the gate reads it')
    dx_center_rms = Column(REAL, comment='RMS of the spatial offset [pix]')
    pct_flagged = Column(REAL, comment='per cent of lines flagged')
    pct_low_sn = Column(REAL, comment='per cent of lines flagged for low S/N')
    pct_meas_fail = Column(REAL, comment='per cent of lines whose measurement failed')
    n_lines = Column(Integer, comment='rows of lines')
    lines_per_fiber = Column(Float(precision=53),
                             comment='unflagged lamp lines (trace centroids on a quartz) per lit fiber; double precision: the gate reads it')
    n_lit_fibers = Column(Integer, comment='fibers of the detector the pfsConfig lights')
    n_fibers = Column(Integer, comment='fibers of the detector lit or behind a black dot')
    n_trace_rows = Column(Integer, comment='trace centroids in lines')
    n_saturated_lines = Column(Integer, comment='lamp or sky lines saturated at their expected position (the SAT mask plane of the calexp)')
    pct_saturated_pixels = Column(REAL, comment="per cent of the pixels within the lit fibers' apertures that are saturated")
    calexp_run = Column(String, comment='Butler RUN of the calexp measured')


class image_quality_qa_species(Base):
    '''Per-species detectorMap fit statistics (the Butler's iqQaSpeciesMetrics), long format
    '''
    __tablename__ = 'image_quality_qa_species'
    __table_args__ = (ForeignKeyConstraint(['processing_id', 'pfs_visit_id', 'camera_name'],
                                           ['image_quality_qa.processing_id',
                                            'image_quality_qa.pfs_visit_id',
                                            'image_quality_qa.camera_name'],
                                           ondelete='CASCADE'), {})

    processing_id = Column(Integer, primary_key=True, autoincrement=False)
    pfs_visit_id = Column(Integer, primary_key=True, autoincrement=False)
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    description = Column(String, primary_key=True, autoincrement=False,
                         comment='line species, Trace included')
    metric = Column(String, primary_key=True, autoincrement=False,
                    comment='fitXRms, fitYRms, fitXSoften, fitYSoften')
    value = Column(REAL)


class dm_line_residual_qa(Base):
    '''dmLineResiduals summary per detector image (the Butler's dmLineResidualSummary); the verdict is in qa_gate
    '''
    __tablename__ = 'dm_line_residual_qa'

    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id', ondelete='CASCADE'),
                           primary_key=True,
                           autoincrement=False)
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False,
                          index=True)
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    spectrograph = Column(Integer)
    arm = Column(String(1))
    camera_set = Column(String, comment='the arms the pfsConfig exposed, e.g. brn')
    obs_type = Column(String)
    seq_type = Column(String,
                      comment="the raw sequence type (W_SEQTYP; the opdb's iic_sequence.sequence_type), e.g. scienceArc, darks, fiberProfiles")
    fitted = Column(Boolean, comment='false when the visit detectorMap fit marked no line')
    n_species = Column(Integer)
    n_species_measured = Column(Integer)
    calib_id = Column(String, comment='Butler dataset id of the detectorMap_calib')
    calib_run = Column(String, comment='Butler RUN of the detectorMap_calib')
    calib_created = Column(DateTime, comment='CALIB_CREATION_DATE of the detectorMap_calib (the header says the date alone)')
    calib_first_visit = Column(Integer)
    calib_last_visit = Column(Integer)


class dm_line_residual_qa_metric(Base):
    '''Line residuals per reference, species, line set and metric (the Butler's dmLineResidualMetrics)
    '''
    __tablename__ = 'dm_line_residual_qa_metric'
    __table_args__ = (ForeignKeyConstraint(['processing_id', 'pfs_visit_id', 'camera_name'],
                                           ['dm_line_residual_qa.processing_id',
                                            'dm_line_residual_qa.pfs_visit_id',
                                            'dm_line_residual_qa.camera_name'],
                                           ondelete='CASCADE'), {})

    processing_id = Column(Integer, primary_key=True, autoincrement=False)
    pfs_visit_id = Column(Integer, primary_key=True, autoincrement=False)
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    reference = Column(String, primary_key=True, autoincrement=False,
                       comment='calib: detectorMap_calib; visit: the visit detectorMap')
    description = Column(String, primary_key=True, autoincrement=False,
                         comment='line species, Trace included')
    status_type = Column(String, primary_key=True, autoincrement=False,
                         comment='BOTH, USED, RESERVED or UNFITTED')
    metric = Column(String, primary_key=True, autoincrement=False,
                    comment='nLines, linesPerFiber, medianDeltaX, robustRmsDeltaX, medianDeltaY, robustRmsDeltaY, medianDeltaYKms')
    value = Column(Float(precision=53), comment='double precision: the gate reads it')


class qa_gate(Base):
    '''The per-image gate: one verdict per detector image, the worst of its checks (drp_qa's metrics.gate)
    '''
    __tablename__ = 'qa_gate'

    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id', ondelete='CASCADE'),
                           primary_key=True,
                           autoincrement=False)
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False,
                          index=True)
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    frame_type = Column(String,
                        comment='the frame type the gate gave the image (drp_qa metrics.registry): one it judges, e.g. science, arc, quartz, twilight or iisArc, or one it does not, e.g. dark; null for a frame with no type, and for a verdict of the gate before the redesign')
    qa_status = Column(String, comment='PASS, WARN, FAIL or UNKNOWN')
    qa_decided_by = Column(String, comment='the check that decided a WARN or FAIL')
    qa_reason = Column(String, comment='the check, the value and the limit crossed; on UNKNOWN, why nothing was judged')
    mode = Column(String, comment='realtime, comparison or backfill')
    decided_at = Column(DateTime)


class twilight_qa(Base):
    '''The twilight sequence check on a detector image: drp_qa's loader measures each exposure of a
    twilight sequence against the sequence's others once it is complete, and stores the numbers here; the
    verdict is in qa_gate. Keyed like the other per-image tables, by the processing (collection and RUN).
    '''
    __tablename__ = 'twilight_qa'

    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id', ondelete='CASCADE'),
                           primary_key=True,
                           autoincrement=False)
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False,
                          index=True)
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    spectrograph = Column(Integer)
    arm = Column(String(1))
    iic_sequence_id = Column(Integer, index=True, comment='the IIC sequence judged (opdb iic_sequence; W_SEQID)')
    seq_name = Column(String, comment='W_SEQNAM')
    n_exposures = Column(Integer, comment='exposures of the sequence in this arm')
    snr = Column(REAL, comment='median S/N per pixel of the exposure in this arm')
    brightness = Column(REAL, comment='median S/N per pixel of the exposure in the brightness arm (b)')
    too_faint = Column(Boolean, comment='below the brightness floor: not a good flat; the RMS is not measured')
    n_reference = Column(Integer,
                         comment='bright exposures in the reference median, this one included; 0 when the RMS is not measured')
    noise = Column(REAL, comment='photon noise expected in the RMS [%]')
    sat_fraction = Column(REAL, comment="largest saturated fraction of a fiber's window on the detector")
    n_measured = Column(Integer, comment='fibers of the detector with a measured flux in this exposure')
    twilight_level_offset = Column(Float(precision=53),
                                   comment="the detector's level against the sequence's, over the field's [%]; null with no measured fiber or no reference; double precision: the gate reads it")
    twilight_resid_rms = Column(Float(precision=53),
                                comment="field RMS beyond photon noise against the sequence's other bright exposures [%]; double precision: the gate reads it")
    twilight_patch = Column(Float(precision=53),
                            comment="deepest coherent deviation: largest |median| over a fiber's nearest neighbours [%]; double precision: the gate reads it")
    twilight_arm_mean = Column(REAL, comment="RMS of the mean of each fiber's b and r residuals [%]")
    twilight_arm_half_diff = Column(REAL, comment="RMS of half the difference of each fiber's b and r residuals [%]")


class qa_normal_value(Base):
    '''A camera's normal value of one metric, for one frame type and lamp or species: what the gate's
    percentage checks compare with (drp_qa's metrics.normalValues). A frame is judged by the latest row
    of its collection valid at or before its visit.
    '''
    __tablename__ = 'qa_normal_value'
    __table_args__ = (
        UniqueConstraint('collection_name', 'metric', 'camera', 'frame_type', 'selector', 'valid_from',
                         name='uq_normal_value'),
    )

    normal_value_id = Column(Integer, primary_key=True, autoincrement=True)
    collection_name = Column(String, nullable=False, comment='the collection whose frames the value judges')
    metric = Column(String, nullable=False)
    camera = Column(String, nullable=False, comment='a camera, e.g. b1; or an arm for a per-arm value')
    frame_type = Column(String, nullable=False, server_default='',
                        comment='the frame type the value is for, as in qa_gate')
    selector = Column(String, nullable=False, server_default='', comment='lamp or species; empty when neither applies')
    valid_from = Column(Integer, nullable=False, comment='the first visit the value judges')
    value = Column(Float(precision=53), nullable=False)
    n_frames = Column(Integer, nullable=False, comment='exposures the value rests on')
    source_visits = Column(String, comment='the visits it was made from')
    accepted_by = Column(String)
    accepted_at = Column(DateTime)
    reason = Column(String, comment='why a value beyond the limits was accepted')


class detector_health_qa(Base):
    '''Detector statistics the reduction records, per amplifier on the CCDs and per detector on the n arm,
    long format: stored, not judged
    '''
    __tablename__ = 'detector_health_qa'

    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id', ondelete='CASCADE'),
                           primary_key=True,
                           autoincrement=False)
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False,
                          index=True)
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    amplifier = Column(String, primary_key=True, autoincrement=False, server_default='',
                       comment='amplifier name; empty for a statistic of the whole detector (the n arm)')
    metric = Column(String, primary_key=True, autoincrement=False)
    value = Column(Float(precision=53), comment='double precision: pixel counts are stored exactly')


class slit_offset_confirmed(Base):
    '''A fiber whose slit offset is a cross-arm outlier in a run's detectorMap_calib: an outlier
    within its MTP ferrule in two or more arms of its spectrograph (drp_qa's
    metrics.slitOffsets.crossArmConfirmed). One row per (observing run, spectrograph, fiber); the
    run-to-run trajectory, which separates a chronic bad fiber from a lasting step or build wobble,
    is read from this table. Keyed by the observing run, not the Butler collection, so a rebuild or
    reprocessing replaces a run's rows rather than adding a set. A snapshot under the outlier
    threshold in force; re-made if that changes, and always rebuildable from the detectorMap_calib.
    '''
    __tablename__ = 'slit_offset_confirmed'
    __table_args__ = (
        UniqueConstraint('run', 'spectrograph', 'fiber_id', name='uq_slit_offset_confirmed'),
    )

    slit_offset_confirmed_id = Column(Integer, primary_key=True, autoincrement=True)
    run = Column(String, nullable=False, comment='the observing run, e.g. run31 (the key)')
    collection_name = Column(String, nullable=False,
                             comment='the detectorMap_calib collection the offsets came from (provenance)')
    spectrograph = Column(Integer, nullable=False)
    fiber_id = Column(Integer, nullable=False)
    n_arms = Column(Integer, nullable=False,
                    comment='arms of the spectrograph the fiber is an outlier in (>=2)')
    arms = Column(String, nullable=False, comment='those arms, e.g. b,m,n,r')
    max_spatial_resid = Column(Float(precision=53),
                               comment='largest |spatial offset - MTP median| over the arms, pixels')
    max_spectral_resid = Column(Float(precision=53),
                                comment='largest |spectral offset - MTP median| over the arms, pixels')
    created_at = Column(DateTime, comment='when the row was written')


class fiber_profiles_qa(Base):
    '''The detector metrics of the fiberProfiles calibration in force on a quartz image, long format
    (drp_qa's fiberProfilesQa task): how many profiles are measurements and how many copies, the
    median width and wing light, and the largest wing light above the slit neighbors. calib_visit0
    and calib_run say which calibration the image measured; its per-fiber rows are in
    fiber_profiles_qa_fiber, under the same two.
    '''
    __tablename__ = 'fiber_profiles_qa'

    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id', ondelete='CASCADE'),
                           primary_key=True,
                           autoincrement=False)
    pfs_visit_id = Column(Integer,
                          ForeignKey('pfs_visit.pfs_visit_id'),
                          primary_key=True,
                          autoincrement=False,
                          index=True)
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    metric = Column(String, primary_key=True, autoincrement=False,
                    comment='nProfiles, nMissing, nPlaceholder, nReplaced, nUnmeasured, medProfileFwhm, medWingFrac, medVariation, maxWingExcess, maxWingExcessReplaced, maxAbsFwhmExcess, minProfileValue')
    value = Column(Float(precision=53), comment='double precision: the gate reads it')
    calib_visit0 = Column(Integer, comment='first visit the calibration was built from; -1 when not known')
    calib_run = Column(String, comment='the Butler RUN the calibration was read from')


class fiber_profiles_qa_fiber(Base):
    '''One fiber of a fiberProfiles calibration (drp_qa's metrics.fiberProfiles): its width, its wing
    light and how that stands above its slit neighbors, and whether the profile is a measurement or
    a copy of nearby fibers'. Keyed by the collection, the detector and the calibration, not by the
    image: every quartz of a run measures the same calibration, and a collection keeps its rows once.
    Another collection that measures the same calibration, a redo with a newer drp_qa, keeps its own.
    processing_id and pfs_visit_id name the image they were last loaded from.
    '''
    __tablename__ = 'fiber_profiles_qa_fiber'

    collection_name = Column(String, primary_key=True, autoincrement=False,
                             comment='the collection whose quartzes measured the rows, as data_processing_pipe2d has it')
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    calib_visit0 = Column(Integer, primary_key=True, autoincrement=False,
                          comment='first visit the calibration was built from; -1 when not known')
    calib_run = Column(String, primary_key=True, autoincrement=False,
                       comment='the Butler RUN the calibration was read from; empty when not known')
    fiber_id = Column(Integer, primary_key=True, autoincrement=False)
    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id', ondelete='SET NULL'),
                           comment='the processing that measured the rows; null once it is deleted')
    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          comment='the quartz the rows were measured on')
    calib_obs_date = Column(DateTime, comment="the calibration's observation date")
    n_swath = Column(Integer, comment='swaths the profile has')
    n_measured = Column(Integer, comment='swaths that could be measured')
    fwhm = Column(Float(precision=53), comment='width at half maximum, median over the swaths [pixels]')
    fwhm_range = Column(Float(precision=53), comment='range of the width over the swaths [pixels]')
    centroid = Column(Float(precision=53), comment='offset of the core from the trace center [pixels]')
    wing_frac = Column(Float(precision=53),
                       comment="fraction of the profile's light 4 pixels or more from the center")
    wing_max = Column(Float(precision=53),
                      comment='highest value 4 pixels or more from the center, as a fraction of the peak')
    minimum = Column(Float(precision=53), comment='lowest value, as a fraction of the peak')
    variation = Column(Float(precision=53),
                       comment="largest departure of a swath from the mean of the fiber's swaths, as a fraction of its peak")
    masked_frac = Column(Float(precision=53), comment='fraction of the samples masked or not finite')
    placeholder = Column(Boolean, comment='the Gaussian stored for a fiber with no light')
    wing_excess = Column(Float(precision=53),
                         comment='wing_frac minus its median over the measured slit neighbors')
    fwhm_excess = Column(Float(precision=53), comment='fwhm minus its median over the measured slit neighbors')
    replaced = Column(Boolean, comment="the profile is the mean of nearby fibers' profiles, not a measurement")
    donors = Column(String, comment='those fibers, space-separated; empty for a measured profile')


class fiber_profiles_qa_swath(Base):
    '''One swath of one fiber of a fiberProfiles calibration: drp_stella's own statistics of it
    (FiberProfile.calculateStatistics), as drp_qa's fiberProfilesQa stores them when a calibration is
    built. The QA dashboard's report on a calibration draws them. Keyed as fiber_profiles_qa_fiber,
    and by the swath. These are drp_stella's definitions: the width is a second moment and the wings
    start 3 pixels from the center, so they are not fiber_profiles_qa_fiber's fwhm and wing_frac.
    '''
    __tablename__ = 'fiber_profiles_qa_swath'

    collection_name = Column(String, primary_key=True, autoincrement=False,
                             comment='the collection the calibration was measured into, as data_processing_pipe2d has it')
    camera_name = Column(String(2), primary_key=True, autoincrement=False,
                         comment='arm and spectrograph, e.g. b1')
    calib_visit0 = Column(Integer, primary_key=True, autoincrement=False,
                          comment='first visit the calibration was built from; -1 when not known')
    calib_run = Column(String, primary_key=True, autoincrement=False,
                       comment='the Butler RUN the calibration was read from; empty when not known')
    fiber_id = Column(Integer, primary_key=True, autoincrement=False)
    swath = Column(Integer, primary_key=True, autoincrement=False,
                   comment="the swath's place up the detector, from 0")
    processing_id = Column(Integer,
                           ForeignKey('data_processing_pipe2d.processing_id', ondelete='SET NULL'),
                           comment='the processing that measured the rows; null once it is deleted')
    pfs_visit_id = Column(Integer, ForeignKey('pfs_visit.pfs_visit_id'),
                          comment='the visit the calibration was resolved for when it was measured')
    swath_row = Column(Float(precision=53),
                       comment='the detector row at the middle of the swath [pixels]')
    centroid = Column(Float(precision=53),
                      comment='center of the profile, from the trace center [pixels]')
    width = Column(Float(precision=53),
                   comment='root of the second moment of the profile [pixels]')
    profile_min = Column(Float(precision=53),
                         comment='lowest value of the profile')
    profile_max = Column(Float(precision=53),
                         comment='highest value of the profile')
    skew = Column(Float(precision=53),
                  comment='third moment of the profile, in units of the width')
    r90 = Column(Float(precision=53),
                 comment='half-width holding 90% of the light [pixels]')
    wing_frac = Column(Float(precision=53),
                       comment='fraction of the light more than 3 pixels from the center')
    variation = Column(Float(precision=53),
                       comment="RMS departure of the swath's profile from the mean of the fiber's swaths")


class cosmic_rays(Base):
    '''Quality of the cosmic rays detection for the visit
    '''
    __tablename__ = 'cosmic_rays'
    __table_args__ = (UniqueConstraint('run_id', 'spectrograph', 'arm'), {})

    run_id = Column(Integer, ForeignKey('data_qa.run_id'),
                    primary_key=True,
                    unique=False,
                    autoincrement=False
                    )
    spectrograph = Column(Integer,
                          primary_key=True,
                          unique=False,
                          autoincrement=False
                          )
    arm = Column(String(1),
                 primary_key=True,
                 unique=False,
                 autoincrement=False
                 )
    tbd = Column(REAL,
                 comment='TBD')

    def __init__(self,
                 run_id,
                 arm,
                 tbd,
                 ):
        self.run_id = run_id
        self.arm = arm
        self.tbd = tbd


class mask(Base):
    '''Information on the bit masks in the reduced products
    '''
    __tablename__ = 'mask'
    __table_args__ = (UniqueConstraint('run_id', 'spectrograph', 'arm'), {})

    run_id = Column(Integer, ForeignKey('data_qa.run_id'),
                    primary_key=True,
                    unique=False,
                    autoincrement=False
                    )
    spectrograph = Column(Integer,
                          primary_key=True,
                          unique=False,
                          autoincrement=False
                          )
    arm = Column(String(1),
                 primary_key=True,
                 unique=False,
                 autoincrement=False
                 )
    number_of_pix_in_each_bit = Column(Integer,
                                       comment='TBD')

    def __init__(self,
                 run_id,
                 arm,
                 number_of_pix_in_each_bit,
                 ):
        self.run_id = run_id
        self.arm = arm
        self.number_of_pix_in_each_bit = number_of_pix_in_each_bit


class h4_persistence(Base):
    '''Quality of the H4RG persistence correction for the visit
    '''
    __tablename__ = 'h4_persistence'
    __table_args__ = (UniqueConstraint('run_id', 'spectrograph'), {})

    run_id = Column(Integer, ForeignKey('data_qa.run_id'),
                    primary_key=True,
                    unique=False,
                    autoincrement=False
                    )
    spectrograph = Column(Integer,
                          primary_key=True,
                          unique=False,
                          autoincrement=False
                          )
    tbd = Column(REAL,
                 comment='TBD')

    def __init__(self,
                 run_id,
                 spectrograph,
                 tbd,
                 ):
        self.run_id = run_id
        self.spectrograph = spectrograph
        self.tbd = tbd


class dichroic_continuity(Base):
    '''Check the dichroic continuity after merging the arms
    '''
    __tablename__ = 'dichroic_continuity'
    __table_args__ = (UniqueConstraint('run_id', 'spectrograph'), {})

    run_id = Column(Integer, ForeignKey('data_qa.run_id'),
                    primary_key=True,
                    unique=False,
                    autoincrement=False
                    )
    spectrograph = Column(Integer,
                          primary_key=True,
                          unique=False,
                          autoincrement=False
                          )
    br_continuity = Column(REAL,
                           comment='TBD')
    rn_continuity = Column(REAL,
                           comment='TBD')

    def __init__(self,
                 run_id,
                 spectrograph,
                 br_continuity,
                 rn_continuity,
                 ):
        self.run_id = run_id
        self.spectrograph = spectrograph
        self.br_continuity = br_continuity
        self.rn_continuity = rn_continuity


''' 1D DRP '''


class redshift_measurement(Base):
    '''Quality of 1D redshift measurements
    '''
    __tablename__ = 'redshift_measurement'

    run_id = Column(Integer, ForeignKey('data_qa.run_id'),
                    primary_key=True,
                    unique=False,
                    autoincrement=False
                    )
    number_of_galaxies = Column(Integer,
                                comment='the number of galaxies classified')
    chisq_mean = Column(REAL,
                        comment='the mean chi^2 in the fitting')
    chisq_median = Column(REAL,
                          comment='the median chi^2 in the fitting')
    chisq_sigma = Column(REAL,
                         comment='the sigma of the chi^2 in the fitting')

    def __init__(self,
                 run_id,
                 number_of_galaxies,
                 chisq_mean,
                 chisq_median,
                 chisq_sigma,
                 ):
        self.run_id = run_id
        self.number_of_galaxies = number_of_galaxies
        self.chisq_mean = chisq_mean
        self.chisq_median = chisq_median
        self.chisq_sigma = chisq_sigma


def make_database(dbinfo):
    '''
    dbinfo is something like this: postgresql://xxxxx:yyyyy@zzz.zzz.zzz.zz/dbname
    '''
    # engine = create_engine('sqlite:///:memory:', echo=True)
    # engine = create_engine('sqlite:///pfs_proto.sqlite', echo=False)
    engine = create_engine(dbinfo)

    Base.metadata.drop_all(engine)

    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    Session()


if __name__ == '__main__':
    import sys
    dbinfo = sys.argv[1]
    print(dbinfo)
    make_database(dbinfo)
