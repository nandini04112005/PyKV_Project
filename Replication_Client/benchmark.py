import time
import requests

BASE_URL = "http://127.0.0.1:8000"
TOTAL_REQUESTS = 100   # you can change this number


def benchmark_set():
    print("\nRunning SET benchmark...")
    start = time.time()

    for i in range(TOTAL_REQUESTS):
        key = f"key{i}"
        value = f"value{i}"
        requests.post(
            BASE_URL + "/set",
            json={"key": key, "value": value}
        )

    end = time.time()
    print_results("SET", start, end)


def benchmark_get():
    print("\nRunning GET benchmark...")
    start = time.time()

    for i in range(TOTAL_REQUESTS):
        key = f"key{i}"
        requests.get(
            BASE_URL + "/get/" + key
        )

    end = time.time()
    print_results("GET", start, end)


def benchmark_delete():
    print("\nRunning DELETE benchmark...")
    start = time.time()

    for i in range(TOTAL_REQUESTS):
        key = f"key{i}"
        requests.delete(
            BASE_URL + "/delete/" + key
        )

    end = time.time()
    print_results("DELETE", start, end)


def print_results(name, start, end):
    total_time = end - start
    avg_time = total_time / TOTAL_REQUESTS
    rps = TOTAL_REQUESTS / total_time

    print(f"{name} Results:")
    print(f"  Total requests : {TOTAL_REQUESTS}")
    print(f"  Total time     : {total_time:.2f} seconds")
    print(f"  Avg time/req   : {avg_time:.4f} seconds")
    print(f"  Requests/sec  : {rps:.2f}")


if __name__ == "__main__":
    print("=== PyKV Benchmark Tool ===")
    benchmark_set()
    benchmark_get()
    benchmark_delete()
