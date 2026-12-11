
def add(a, b):
    return a + b


def dispatch_tool(name, arguments):

    tools = {
        "add": add
    }

    if name not in tools:
        return {
            "status": "rejected",
            "error": "Unknown tool"
        }

    result = tools[name](**arguments)

    return {
        "status": "ok",
        "result": result
    }
