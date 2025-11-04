import os


def get_paths(path, dir):
    subdirs_list = os.listdir(path)
    for subdir in subdirs_list:
        path_ext = "/".join([path, subdir])
        if subdir == dir:
            print(path_ext)
        get_paths(path_ext, dir)
    return


start_path = "./tree"
directory_to_find = "cpp"
get_paths(start_path, directory_to_find)
