init python early:
    # Force desktop GUI on iOS by removing mobile variants
    # and adding desktop variants. This runs before gui.rpyc
    # so all variant("small") checks will return False,
    # preventing phone-specific GUI overrides.
    for v in ('small', 'touch', 'mobile'):
        if v in renpy.config.variants:
            renpy.config.variants.remove(v)
    for v in ('pc', 'large'):
        if v not in renpy.config.variants:
            renpy.config.variants.append(v)
