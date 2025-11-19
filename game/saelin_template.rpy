init:
    define SOCIALS_URL = {
        "ITCH_URL": "https://saelinstudios.itch.io/",
        #"YOUTUBE_URL": "https://www.youtube.com/@SaeLinStudios",
        "DISCORD_URL": "https://discord.com/invite/KNGEUGuEZY",
        "PATREON_URL": "https://www.patreon.com/cw/SaeLinStudios",
        "XTWITTER_URL": "https://x.com/SaelinStudios",
        #"INSTAGRAM_URL": "https://www.instagram.com/saelinstudios/",
        #"PINTEREST_URL": "https://pinterest.com/saelinstudios/"
    }


screen socials(xposition, yposition):
    frame:
        pos(xposition, yposition)
        textbutton "FOLLOW US!" action CaptureFocus("expand_socials")
    if GetFocusRect("expand_socials"):
        dismiss action ClearFocus("expand_socials")
        nearrect:
            focus "expand_socials"
            frame:
                modal True
                vbox:
                    for index, value in enumerate(SOCIALS_URL):
                        textbutton "[value]" action OpenURL(SOCIALS_URL[value])