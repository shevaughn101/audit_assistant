from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="ai-audit-assistant",
    version="1.0.0",
    author="Shevaughn",
    author_email="your.email@example.com",
    description="AI Audit Assistant - Identify high-value AI solutions for professional services",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/shevaughn101/audit_assistant",
    packages=find_packages(),
    py_modules=["audit_assistant", "gui"],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Office/Business",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: MacOS",
        "Operating System :: POSIX :: Linux",
    ],
    python_requires=">=3.8",
    install_requires=[
        "google-generativeai>=0.3.0",
    ],
    entry_points={
        "console_scripts": [
            "ai-audit-tool=audit_assistant:main",
        ],
        "gui_scripts": [
            "ai-audit-assistant=gui:main",
        ],
    },
    include_package_data=True,
    keywords="ai audit professional-services kpmg adoption",
)
