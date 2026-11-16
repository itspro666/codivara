"""Strict, bounded API protocol models for the Codivara isolated runner."""
from __future__ import annotations

from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=False)


class TestCase(StrictModel):
    testCaseId: int = Field(gt=0)
    stdin: str = Field(max_length=16_384)

    @field_validator("stdin")
    @classmethod
    def stdin_byte_limit(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 16_384:
            raise ValueError("test input exceeds the UTF-8 byte limit")
        if "\x00" in value:
            raise ValueError("test input contains a NUL byte")
        return value


class Limits(StrictModel):
    timeLimitMs: int = Field(ge=100, le=10_000)
    memoryLimitMb: int = Field(ge=32, le=256)
    outputLimitBytes: int = Field(ge=256, le=65_536)
    compileTimeoutMs: int = Field(ge=500, le=30_000)


class ExecuteRequest(StrictModel):
    submissionId: UUID
    language: Literal["python", "java", "cpp", "javascript"]
    languageVersion: Literal["Python 3.12", "Java 21", "C++20", "Node.js 22"]
    sourceCode: str = Field(min_length=1, max_length=32_768)
    tests: list[TestCase] = Field(min_length=1, max_length=50)
    limits: Limits

    @field_validator("sourceCode")
    @classmethod
    def source_byte_limit(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 32_768:
            raise ValueError("source exceeds the UTF-8 byte limit")
        if "\x00" in value:
            raise ValueError("source contains a NUL byte")
        return value

    @model_validator(mode="after")
    def unique_test_ids_and_version(self) -> "ExecuteRequest":
        ids = [case.testCaseId for case in self.tests]
        if len(ids) != len(set(ids)):
            raise ValueError("testCaseId values must be unique")
        expected = {
            "python": "Python 3.12",
            "java": "Java 21",
            "cpp": "C++20",
            "javascript": "Node.js 22",
        }[self.language]
        if self.languageVersion != expected:
            raise ValueError("language and languageVersion do not match")
        return self


class TestResult(StrictModel):
    testCaseId: int
    status: Literal[
        "COMPLETED", "TIME_LIMIT_EXCEEDED", "MEMORY_LIMIT_EXCEEDED",
        "OUTPUT_LIMIT_EXCEEDED", "RUNTIME_ERROR",
    ]
    stdout: str | None = None
    stderr: str | None = None
    exitCode: int | None = None
    executionTimeMs: int = Field(ge=0, le=60_000)
    memoryMb: int = Field(ge=0, le=4096)


class ExecuteResponse(StrictModel):
    compileStatus: Literal["SUCCESS", "COMPILE_ERROR"]
    compilerMessage: str = ""
    results: list[TestResult]
