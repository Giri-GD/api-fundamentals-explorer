import time

def measure_api_call(func, *args):

    start = time.time()

    result = func(*args)

    end = time.time()

    latency = round((end - start) * 1000, 2)

    return result, latency
