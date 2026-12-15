"""AgentTeam: a mutable ADT for the agents that answer one medical case."""
import re

from mdcep.llm import LLMClient
from mdcep.models import VALID_DIFFICULTIES, DecisionRecord, MedicalCase

MODERATOR = "moderator"


def parse_difficulty(reply: str) -> str:
    """Return the difficulty level named in a model reply.

    Requires: reply is a string.
    Ensures: the result is the most severe level named in the reply, or
        "advanced" if it names none (never under-triage).
    Raises: TypeError if reply is not a string.
    """
    if not isinstance(reply, str):
        raise TypeError("reply must be a string")
    found = [rank for rank, level in enumerate(VALID_DIFFICULTIES)
             if re.search(rf"\b{level}\b", reply.lower())]
    return VALID_DIFFICULTIES[max(found, default=len(VALID_DIFFICULTIES) - 1)]


class AgentTeam:
    """A team of agent roles, one of which is the moderator.

    Abstraction function:
        AF(_llm, _members) = the medical team whose roles are _members, in
        speaking order, where MODERATOR has the final say and every agent
        thinks using _llm.

    Representation invariant:
        _llm is an LLMClient.
        _members is a list of non-blank strings with no duplicates.
        MODERATOR is in _members (so there is exactly one).

    Safety from rep exposure:
        Fields are private. The constructor copies the caller's list and
        members() returns a new list. Strings are immutable, and route()
        returns an immutable DecisionRecord.

    Not thread-safe: give each worker its own team.
    """

    def __init__(self, llm: LLMClient, members):
        """Create a team.

        Requires: llm is an LLMClient; members is a list or tuple of
            distinct non-blank roles that includes MODERATOR.
        Ensures: members() equals list(members).
        Raises:
            TypeError: if an argument has the wrong type.
            ValueError: if a role is blank or repeated, or MODERATOR is missing.
        """
        if not isinstance(llm, LLMClient):
            raise TypeError("llm must be an LLMClient")
        if not isinstance(members, (list, tuple)):
            raise TypeError("members must be a list or tuple of strings")
        copied = list(members)                       # defensive copy in
        for role in copied:
            self._validate_role(role)
        if len(set(copied)) != len(copied):
            raise ValueError("roles must not repeat")
        if MODERATOR not in copied:
            raise ValueError("a team needs a moderator")
        self._llm = llm
        self._members = copied
        assert self._check_rep()

    @staticmethod
    def _validate_role(role):
        if not isinstance(role, str):
            raise TypeError("every role must be a string")
        if not role.strip():
            raise ValueError("roles must not be blank")

    def _check_rep(self) -> bool:
        """Assert the representation invariant; return True if it holds."""
        assert isinstance(self._llm, LLMClient), "llm is not an LLMClient"
        assert isinstance(self._members, list), "members is not a list"
        assert all(isinstance(r, str) and r.strip()
                   for r in self._members), "blank or non-string role"
        assert len(set(self._members)) == len(self._members), "repeated role"
        assert MODERATOR in self._members, "no moderator"
        return True

    def members(self) -> list:
        """Return the roles in speaking order.

        Ensures: the result is a new list; changing it never affects the team.
        """
        assert self._check_rep()
        result = list(self._members)                 # defensive copy out
        assert self._check_rep()
        return result

    def add_member(self, role: str) -> None:
        """Add a role at the end of the speaking order.

        Requires: role is a non-blank string not already in the team.
        Ensures: members() is the old list followed by role.
        Raises: TypeError if role is not a string; ValueError if it is
            blank or already present.
        """
        assert self._check_rep()
        self._validate_role(role)
        if role in self._members:
            raise ValueError(f"role already in team: {role}")
        self._members.append(role)
        assert self._check_rep()

    def remove_member(self, role: str) -> None:
        """Remove a role from the team.

        Requires: role is in the team and is not MODERATOR.
        Ensures: members() is the old list without role.
        Raises: ValueError if role is absent or is MODERATOR.
        """
        assert self._check_rep()
        if role == MODERATOR:
            raise ValueError("the moderator cannot be removed")
        if role not in self._members:
            raise ValueError(f"role not in team: {role}")
        self._members.remove(role)
        assert self._check_rep()

    def route(self, case: MedicalCase, level=None) -> DecisionRecord:
        """Decide how hard a case is and answer it.

        Requires: case is a MedicalCase; level is None or a difficulty level.
            If level is None, the model is asked to classify the case.
        Ensures: the team is unchanged and the record has case.case_id.
            "basic": one agent answers (the first specialist, or the
            moderator if there is none).
            Otherwise every specialist gives an opinion, then the moderator
            decides, and the record lists all members.
        Raises:
            TypeError: if case is not a MedicalCase.
            ValueError: if level is unknown or the final answer is blank.
        """
        assert self._check_rep()
        if not isinstance(case, MedicalCase):
            raise TypeError("case must be a MedicalCase")

        options = " ".join(f"({k}) {v}" for k, v in case.options)
        query = f"{case.question} Options: {options}"
        if level is None:
            level = parse_difficulty(self._llm.ask(
                "Reply with basic, intermediate or advanced.\n" + query))
        elif level not in VALID_DIFFICULTIES:
            raise ValueError(f"unknown level: {level!r}")
        difficulty = level

        specialists = [r for r in self._members if r != MODERATOR]
        if difficulty == "basic":
            members = specialists[:1] or [MODERATOR]
            answer = self._llm.ask(f"You are the {members[0]}. {query}")
        else:
            opinions = "\n".join(
                f"{r}: {self._llm.ask(f'You are the {r}. {query}')}"
                for r in specialists)
            members = self._members
            answer = self._llm.ask(
                f"You are the {MODERATOR}. {query}\nOpinions:\n{opinions}")

        record = DecisionRecord(case.case_id, difficulty, members, answer)
        assert self._check_rep()
        return record