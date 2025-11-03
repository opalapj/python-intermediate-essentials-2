FIRST_CONST = 1
_SECOND_CONST = 2
__THIRD_CONST = 3


class FirstClass:
    first_class_var = 1
    _second_class_var = 2
    __third_class_var = 3


class _SecondClass:
    first_class_var = 1
    _second_class_var = 2
    __third_class_var = 3


class __ThirdClass:
    first_class_var = 1
    _second_class_var = 2
    __third_class_var = 3


def first_function():
    pass


def _second_function():
    pass


def __third_function():
    pass
