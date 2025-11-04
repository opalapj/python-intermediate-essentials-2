try:
    raise Exception(1, 2, 3)
    # raise Exception(1)
except Exception as e:
    print(len(e.args))
    print(e)
