from setuptools import setup, find_packages

print("------",find_packages())

setup(
    name='multistage_flask_app',
    version='0.1.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "blinker==1.9.0",
        "click==8.3.1",
        "Flask==3.1.2",
        "gunicorn==23.0.0",
        "itsdangerous==2.2.0",
        "Jinja2==3.1.6",
        "mariadb==1.1.14",
        "MarkupSafe==3.0.3",
        "packaging==25.0",
        "Werkzeug==3.1.3"
    ],
    entry_points={
        'console_scripts': [
            'multistage_flask_app=multi_stage_flask_app.app:main',
        ],
    },
)   