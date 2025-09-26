\# LinkedList – Time \& Space Complexity



\## Operations



| Operation         | Average Time | Worst Time | Space (Aux) | Notes |

|-------------------|--------------|------------|-------------|-------|

| `prepend`         | O(1)         | O(1)       | O(1)        | Insert at head. |

| `append`          | O(n)         | O(n)       | O(1)        | No tail pointer; traversal needed. |

| `insert(i, x)`    | O(n)         | O(n)       | O(1)        | Find node at `i-1`. |

| `get(i)`          | O(n)         | O(n)       | O(1)        | Sequential scan. |

| `set(i, x)`       | O(n)         | O(n)       | O(1)        | Sequential scan. |

| `index\_of(x)`     | O(n)         | O(n)       | O(1)        | Linear search. |

| `pop\_front`       | O(1)         | O(1)       | O(1)        | Remove head. |

| `remove\_at(i)`    | O(n)         | O(n)       | O(1)        | Find `i-1`, relink. |

| `remove(x)`       | O(n)         | O(n)       | O(1)        | Scan for first match. |

| `reverse`         | O(n)         | O(n)       | O(1)        | In-place pointer flip. |

| Iteration         | O(n)         | O(n)       | O(1)        | One pass through nodes. |



\## Enterprise Web Dev Scenarios



\- \*\*Streaming/Chunked Processing:\*\* Build a singly linked list of items as they stream in (e.g., log lines) where you frequently consume from the head (`pop\_front`)—no costly shifts like arrays.

\- \*\*Implement Other Structures:\*\* Use as a basis for a \*\*Queue\*\* (track head/tail) or a \*\*Stack\*\* (push/pop at head) inside a web worker/microservice.

\- \*\*Low-Level Cache Buckets / LRU Skeleton:\*\* Nodes can be moved to front; later extend to doubly linked for true O(1) updates.

\- \*\*Backpressure-Friendly Pipelines:\*\* In message processing (e.g., Celery/RQ-like patterns), linked lists avoid large contiguous allocations.



