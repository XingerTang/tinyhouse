import datetime
from functools import wraps


def time_func(text):
    # This creates a decorator with "text" set to "text"
    def timer_dec(func):
        # This is the returned, modified, function
        @wraps(func)
        def timer(*args, **kwargs):
            start_time = datetime.datetime.now()
            values = func(*args, **kwargs)
            print(
                f"{text}: {(datetime.datetime.now() - start_time).total_seconds():.2f} seconds"
            )
            return values

        return timer

    return timer_dec
