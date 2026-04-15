init 1000 python:
    def gallery_anonymous50000_revert_patch_functions():
        for func in Anonymous50000_var.gallery_anonymous50000_backup_functions.keys():
            exec(str(func) + ' = Anonymous50000_var.gallery_anonymous50000_backup_functions[func]')
        Anonymous50000_var.gallery_anonymous50000_backup_functions = {}
