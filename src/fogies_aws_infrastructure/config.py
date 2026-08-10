"""Pydantic model for infrastructure.toml configuration."""

import tomllib
from pathlib import Path

from pydantic import BaseModel


class _AwsConfig(BaseModel):
    profile: str


class FogiesAwsInfrastructureConfig(BaseModel):
    aws: _AwsConfig

    @staticmethod
    def load(path: Path) -> "FogiesAwsInfrastructureConfig":
        """Load and validate configuration from a TOML file.

        Raises FileNotFoundError if the file does not exist, with a message
        pointing to the template.
        """
        if not path.exists():
            raise FileNotFoundError(
                "Infrastructure configuration file not found: '{}'.\nSee provided template.".format(
                    path
                )
            )
        with path.open("rb") as f:
            data = tomllib.load(f)
        return FogiesAwsInfrastructureConfig.model_validate(data)
