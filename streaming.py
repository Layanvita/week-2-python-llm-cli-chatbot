
import asyncio


async def simulated_stream(interrupt=False):

    chunks = ["Hello", " from", " chatbot"]

    for index, chunk in enumerate(chunks):

        await asyncio.sleep(0)

        if interrupt and index == 2:
            raise RuntimeError("Stream interrupted")

        yield chunk


async def collect_stream(interrupt=False):

    result = []

    async for chunk in simulated_stream(interrupt):
        result.append(chunk)

    return "".join(result)
