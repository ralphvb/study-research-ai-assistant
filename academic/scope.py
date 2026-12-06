"""Define academic scope and assess project purpose."""

import json
from typing import Literal

from pydantic import BaseModel, Field

from llm.chat import ChatClient, ChatMessage

SCOPE_RULES = (
    "Support academic study and research, including self-directed academic study. "
    "Evaluate the primary objective and intended use of the requested work. "
    "An academic purpose identifies a concrete learning objective, research "
    "question, or scholarrly task. Elegible work includes understanding concepts, "
    "comparing theories or methods, evaluating sources, analyzing evidence, "
    "and developing or reviewing academic arguments or research designs. "
    "Applied work and technical exercises qualify when they serve a concrete "
    "learning or research objective. "
    "When the primary objective is to carry our personal, professional, "
    "commercial, or operational task, it is outside scope unless the requested "
    "work serves a ubstantive academic objective. "
    "If the purpose is too vague to classify, or combines academic and "
    "operational aims without specifying which work is requested, ask one "
    "focused question about what the user intends to learn or investigate. "
    "base the decision on the stated objective. Do not infer academic intent "
    "from the topic, file type, source institutional affiliation, or labels. "
    "Return only a JSON object."
)


class ScopeDecision(BaseModel):
    """Describe whether the stated project purposeis academic."""

    status: Literal["academic", "out_of_scope", "unclear"]
    reason: str = Field(min_length=1)


def assess_purpose(client: ChatClient, purpose: str) -> ScopeDecision:
    """Classify the project purpose using only its description."""
    response = client.chat(
        [
            ChatMessage(
                role="system",
                content=(
                    SCOPE_RULES
                    + ' Return status ("academic", "out_of_scope", or "unclear") '
                    "snd reason (a brief explanation)"
                ),
            ),
            ChatMessage(
                role="user",
                content=json.dumps({"purpose": purpose}, ensure_ascii=False),
            ),
        ]
    )
    return ScopeDecision.model_validate_json(response.content)
