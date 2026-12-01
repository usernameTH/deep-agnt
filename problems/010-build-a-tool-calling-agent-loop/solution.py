def run_agent(question, model, tools, max_turns=5):
    messages = [{"role": "user", "content": question}]
    tool_specs = tools.specs()

    for _ in range(max_turns):
        response = model.messages.create(
            messages=messages,
            tools=tool_specs,
            max_tokens=1024,
        )
        messages.append({
            "role": "assistant",
            "content": [block.to_dict() for block in response.content],
        })

        if response.stop_reason == "end_turn":
            return response.text

        results = []
        for call in response.tool_calls:
            result = {
                "type": "tool_result",
                "tool_use_id": call.id,
            }

            try:
                result["content"] = str(tools.call(call.name, call.input))
            except Exception as error:
                result["content"] = str(error)
                result["is_error"] = True

            results.append(result)

        messages.append({"role": "user", "content": results})

    return None
    
    
