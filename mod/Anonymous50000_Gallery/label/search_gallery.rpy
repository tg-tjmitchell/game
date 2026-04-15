label gallery_anonymous50000_search_keyword:
    image set_bg = "mod/images/gallery.webp"
    scene set_bg
    # $ keyword = renpy.input("Input to filter(empty all):")
    call screen gallery_anonymous50000_searched_scene(filter_answer)
    return

label gallery_anonymous50000_search_all_keyword:
    image set_bg = "mod/images/gallery.webp"
    scene set_bg
    # $ keyword = renpy.input("Search" + " : ")
    call screen gallery_anonymous50000_searched_scene_all(filter_answer)
    return

label gallery_anonymous50000_search_all_except_gallery_keyword:
    image set_bg = "mod/images/gallery.webp"
    scene set_bg
    call screen gallery_anonymous50000_searched_all_except_already_in_gallery(filter_answer)
    return
