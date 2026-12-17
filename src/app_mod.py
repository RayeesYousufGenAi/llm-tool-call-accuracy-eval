def score_tool_call(pred_name: str, pred_args: dict, gold_name: str, gold_args: dict) -> dict:
    name_ok = pred_name == gold_name
    args_ok = pred_args == gold_args
    return {'name_match': name_ok, 'args_match': args_ok, 'exact_match': name_ok and args_ok}
