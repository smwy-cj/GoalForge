# -*- coding: utf-8 -*-
"""P2 (full-context) addition: candidate found only during the whole-document review.

Not present in batch increments B1-B4; first noticed in stage C, recorded as pass P2.
"""

CANDIDATES = [
    dict(cid="C092", stmt="检索研究的结果更准确，不漏掉真正合适的方案",
         mod="条件性意愿（'if I was able to more accurately research for things'），并在他处重申'Make sure I'm not missing something'",
         ctx=["阶段 B 只记入'更快/更多组合'（C089），漏掉并列的准确性诉求；全篇校正时补记"],
         origin="explicit",
         ev=[("DOC003:T149", "if I was able to more accurately research for things while spending less time at it", "basis"),
             ("DOC003:T081", "Make sure I'm not missing something.", "basis")]),
]
