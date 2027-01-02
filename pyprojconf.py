from dataclasses import replace

from pyprojkit import (
    GitHubConfig,
    PreflightWorkflowConfig,
    ProjectConfig,
    PythonVersions,
    ReleaseWorkflowConfig,
    RequiresPython,
    TestConfig,
    create_recommended_tools,
)

config = ProjectConfig(
    packages="mdforge",
    description="Pythonic multi-flavor Markdown generator",
    requires_python=RequiresPython((3, 12)),
    pinned_python=PythonVersions(3, (12, 14)),
    tools=replace(
        create_recommended_tools(),
        # testcases write to fixed paths in test/__out__
        test=replace(TestConfig.create_recommended(), parallel_safe=False),
    ),
    typed=True,
    python_version_file=True,
    uv_build_backend=True,
    github=GitHubConfig(
        repo="mm21/mdforge",
        preflight_workflow=PreflightWorkflowConfig(),
        release_workflow=ReleaseWorkflowConfig(),
    ),
    process_readme=True,
)
