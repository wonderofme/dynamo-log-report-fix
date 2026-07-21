# dynamo/log-report

Fixed Terminal-Bench 2 (Harbor) task for the Project Dynamo assessment.

## Verify

```bash
harbor run -p log-report -a oracle      # expect reward 1
harbor run -p log-report --agent nop    # expect reward 0
```
