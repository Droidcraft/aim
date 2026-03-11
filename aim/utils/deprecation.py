import logging


logger = logging.getLogger(__name__)

DEFAULT_MSG_TEMPLATE = 'This functionality will be removed in'


def python_version_deprecation_check():
    """Check for deprecated Python versions.

    Note: Python 3.7 and 3.8 support has been dropped. This package requires Python 3.9+.
    """
    pass


def deprecation_warning(*, remove_version: str, msg: str, remove_msg_template: str = DEFAULT_MSG_TEMPLATE):
    logger.warning(msg)
    logger.warning(f'{remove_msg_template} Aim version {remove_version}')
