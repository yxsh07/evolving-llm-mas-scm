from setuptools import setup, find_packages

setup(
    name="mas_scm_evolution",
    version="1.0.0",
    description="Evolving Negotiation Policies in MAS Supply Chains",
    author="Antigravity",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "mesa>=2.0.0",
        "deap>=1.3.0",
        "pandas>=1.5.0",
        "matplotlib>=3.5.0",
        "numpy>=1.21.0",
    ],
    entry_points={
        "console_scripts": [
            "run_experiments=orchestrator:run_experiment",
        ],
    },
)
