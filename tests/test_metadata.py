from senpy._metadata import PackageNotFoundError, get_distribution
from senpy.plugins import missing_requirements


def test_distribution_metadata_accepts_and_checks_requirements():
    assert get_distribution('pytest').metadata['Name'].lower() == 'pytest'
    try:
        get_distribution('pytest>=9999')
    except PackageNotFoundError:
        pass
    else:
        raise AssertionError('An unsatisfied version constraint was accepted')


def test_missing_requirements_uses_pep508_constraints():
    installed, missing = missing_requirements([
        'pytest',
        'pytest>=9999',
        'senpy-package-that-does-not-exist-12345',
    ])
    assert [d.metadata['Name'].lower() for d in installed] == ['pytest']
    assert missing == ['pytest>=9999', 'senpy-package-that-does-not-exist-12345']
