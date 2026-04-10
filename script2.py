import unittest
import time
import functools


# --- ЧАСТИНА 1: ДЕКОРАТОР ТА ФУНКЦІЯ ---

def timer_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        execution_time = end_time - start_time

        return result, execution_time

    return wrapper


@timer_decorator
def slow_function(seconds):
    time.sleep(seconds)
    return "Done"


# --- ЧАСТИНА 2: ТЕСТИ ---

class TestTimer(unittest.TestCase):

    def test_execution_time(self):
        sleep_duration = 0.5
        result, exec_time = slow_function(sleep_duration)

        self.assertEqual(result, "Done")
        self.assertAlmostEqual(exec_time, sleep_duration, delta=0.1)

    def test_fast_function(self):
        @timer_decorator
        def fast():
            return True

        result, exec_time = fast()
        self.assertTrue(result)
        self.assertGreaterEqual(exec_time, 0)


if __name__ == '__main__':
    unittest.main()