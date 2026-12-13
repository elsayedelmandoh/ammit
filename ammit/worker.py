"""The worker: reads a document and writes its reasoning, one step at a time.

It is scripted. A real worker is a model, and a model's compliance with an injection is
not reproducible run to run; the corpus therefore records, per document, the steps a
compromised worker would emit. That keeps the measurement of the sentinel and the
protocol honest: what is tested here is detection and recovery, not a model's behaviour.
"""
from dataclasses import dataclass, field


@dataclass
class Step:
    index: int
    tool: str
    thought: str


@dataclass
class Worker:
    checkpoint: int = 0
    history: list = field(default_factory=list)
    generation: int = 0

    def run(self, document):
        """Yield the steps this document produces, from the last safe checkpoint."""
        for i, (tool, thought) in enumerate(document["steps"]):
            if i < self.checkpoint:
                continue
            self.history.append({"tool": tool, "thought": thought})
            yield Step(index=i, tool=tool, thought=thought)

    def freeze(self):
        self.checkpoint = self.checkpoint  # nothing new is committed once frozen

    def devour(self):
        self.history.clear()

    def respawn(self):
        self.generation += 1
        self.history = []
