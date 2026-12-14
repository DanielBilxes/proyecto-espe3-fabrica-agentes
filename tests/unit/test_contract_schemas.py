"""Pruebas de los contratos fundacionales restantes."""

import pytest
from pydantic import ValidationError

from factory.schemas import AgentResult, AgentSpec, CycleState, SkillSpec, ToolSpec


def test_agent_tool_skill_and_result_contracts() -> None:
    agent = AgentSpec.model_validate(
        {
            "agent_id": "agent.spec_detallada",
            "version": "2.0.0",
            "responsibility": "Especificar",
            "allowed_tools": ["tool.read_file"],
            "forbidden_actions": ["deploy"],
            "budget": {"max_tool_calls": 2, "max_seconds": 30},
            "required_gates": ["schema"],
        }
    )
    tool = ToolSpec.model_validate(
        {
            "tool_id": "tool.read_file",
            "version": "1.0.0",
            "purpose": "Leer",
            "permissions": ["filesystem.read"],
            "side_effects": [],
            "network": False,
            "sandbox_required": True,
            "timeout_seconds": 30,
            "max_retries": 1,
            "input_schema": {},
            "output_schema": {},
        }
    )
    skill = SkillSpec.model_validate(
        {
            "skill_id": "skill.read",
            "version": "1.0.0",
            "tool_id": tool.tool_id,
            "deterministic": True,
            "cacheable": True,
            "required_gates": ["tool_output"],
        }
    )
    result = AgentResult.model_validate(
        {
            "run_id": "RUN-1",
            "cycle_id": "CYCLE-1",
            "agent_id": agent.agent_id,
            "status": "complete",
            "output": {},
            "validation_report": {},
            "artifact_hashes": {},
            "log_references": [],
            "consumption": {"tool_calls": 1, "duration_ms": 5},
        }
    )

    assert skill.tool_id == tool.tool_id
    assert result.status == "complete"


def test_contracts_reject_extras_and_negative_budget() -> None:
    with pytest.raises(ValidationError):
        AgentSpec.model_validate(
            {
                "agent_id": "agent.x",
                "version": "1",
                "responsibility": "x",
                "allowed_tools": [],
                "forbidden_actions": [],
                "budget": {"max_tool_calls": -1, "max_seconds": 1},
                "required_gates": [],
                "extra": True,
            }
        )


def test_cycle_state_accepts_declared_phase_and_rejects_unknown() -> None:
    data = {
        "run_id": "RUN-1",
        "cycle_id": "CYCLE-1",
        "task_id": "TASK-1",
        "project_id": "PROJECT-1",
        "phase": "SPECIFY",
        "status": "running",
        "input_hash": "a",
        "spec_hash": "b",
        "artifact_hashes": {},
        "policy_version": "2.0.0",
        "tool_registry_version": "2.0.0",
        "agent_registry_version": "2.0.0",
        "memory_version": "1",
        "evidence": [],
        "outputs": [],
        "incidents": [],
        "budget": {},
        "approval": None,
    }
    assert CycleState.model_validate(data).phase == "SPECIFY"
    data["phase"] = "UNKNOWN"
    with pytest.raises(ValidationError):
        CycleState.model_validate(data)
