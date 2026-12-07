# Hard cases when extracting a flow

| Situation | Handling |
|---|---|
| No entry point found | List up to 5 nearest candidates with `file:line` and ask the user to choose. Never pick one yourself and write as if certain. |
| Logic outside the source (stored procedure, trigger, config, rule engine, third-party service) | Describe up to the outbound call; mark the inside `[cần xác nhận với BA/dev]` and add it to "Câu hỏi còn mở". If `.sql` files exist in the repo, read and trace them like code. |
| Feature flags, per-environment config | Draw the on/off condition as a branch in the diagram; real values per environment are open questions. |
| Dead code or branches nobody calls | Keep out of the main flow. Note separately in the appendix as "không thấy nơi gọi". |
| Several versions coexist (v1/v2, old and new controller) | Ask which version to describe; never merge two versions into one flow. |
| Flow spans several services or queues | Each service is a lane in the diagram (`subgraph`). With `--depth=external`, follow the queue to the consumer; if the other service's source is missing, stop at the boundary and add a question. |
| Async processing, retry, timeout | State in the error flow: number of attempts, wait time, data state when attempts run out (per code, not assumptions). |
| Old docs contradict the code | Describe per code; record the contradiction in "Câu hỏi còn mở" for the BA to decide. |
| Request too broad ("toàn bộ module đơn hàng") | Propose a list of sub-flows and ask which one to do first. |
