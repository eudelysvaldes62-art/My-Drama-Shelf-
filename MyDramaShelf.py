import flet as ft
import json
import os
import asyncio

# =====================================================
# MYDRAMASHELF - FLET 1.0
# =====================================================

# COLORES
DARK = "#E8E1D5"
DARK_CARD = "#84B3CE"

LAVENDER = "#16587B"
LIGHT_BLUE = "#84B3CE"

WHITE = "#16587B"
GRAY = "#466F83"

PURPLE_DARK = "#16587B"
ACCENT_PINK = "#84B3CE"

BACKGROUND = "#E8E1D5"

DATA_FILE = "mydramashelf_data.json"


# =====================================================
# CREAR DRAMAS
# =====================================================

def new_drama(
    title,
    country,
    genre,
    episodes,
    tipo,
    release_day,
    image="",
    rating="",
    description=""
):
    return {
        "title": title,
        "country": country,
        "genre": genre,
        "episodes": episodes,
        "rating": rating,
        "type": tipo,
        "release_day": release_day,
        "image": image,
        "description": description,
        "year": ""
    }


# =====================================================
# DRAMAS
# =====================================================


DRAMAS = [
    # =====================================
    # TUS 5 PRODUCCIONES ORIGINALES
    # =====================================
    {
        "title": "Leap Day",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 12,
        "rating": "8.8",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/kbU_p4xV6fY40IeTKHbdxP2e9NI_DGU8dQWLh-2aiYx7OAe_yM1QGWVgnowD2hm3iZA693lDlIHYMMMrHT5c8yb4N9hzE-_m0oKzSYeCrBx59X1g38BBlANuVken95E5_ye4rHxA18STNb-ncjxd82QlWdZCA-KhADnp59AoCFzRo2ConeRu9RX21Uo3JwIo?purpose=fullsize",
        "description": "Two young men born on February 29 share a mysterious curse that puts their loved ones in danger every four years. As they approach their twentieth birthday, they try to uncover the truth and change their fate."
    },
    {
        "title": "See You Again",
        "country": "China",
        "genre": "Series",
        "episodes": 30,
        "rating": "8.2",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/wu566zIUhx5hykTRegc4aRWhb7oZhXmOb_0gx-mUAnY--hqPNCD_-k0DcNHi0eNFlG90tDHNyII9w4kzn5vdW1EFdyswwQGSj71ALYI3c06D6uh-TyJjBQ2_kzOgTnNatXSXxd6BuHFcvFy6dG6pWYagPE5dgPMbyvpXujbekbGyeIawfEFtcPAvNtt2RjDA?purpose=fullsize",
        "description": "A famous actor from the Republican era mysteriously travels through time and meets a young screenwriter in the modern world. As they work together, they discover secrets, unexpected connections, and love."
    },
    {
        "title": "Better Days",
        "country": "China",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.5",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/FBRTMJEmFEUqk4smIaehLiHjt0r-JGe2JHihK1ZEIc5f6ftF1rQoIgCfzY2Vu37f-arNPIiIV2yKZFUXIk0BScFVHA4p6Nw7wb1eW6IXISHsEnY-53XQPFqVrFOmkTd9d6U4vUeRQR83vMhNTM3Y1AGIHl2uiceb-vvesg3kSGNzmTemzVTbPQeOijbAOPwB?purpose=fullsize",
        "description": "A bullied high school student forms an unexpected bond with a young man who becomes her protector. Together, they face difficult circumstances while searching for hope and a better future."
    },
    {
        "title": "20th Century Girl",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.5",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/x_56ckm4nO-zluS18T0mEx4l0sXPVR29stx6AATkK9Z_eNWlkWP1afAOa5c02wcXV-v5ovrUE3cVSyu7i8iW3zdJFN0kP0tcL2koI1XwOSEXDiLAAeD0R77jXmDp0bNxazkTJ5cSJ-BdKEYHn1Pfb9DnC45hoYs5QjyGD2hGCJWUqLfEnPY_o_qZN0BQECfF?purpose=fullsize",
        "description": "In 1999, a teenage girl promises to keep an eye on her best friend's crush. However, as she gets closer to him, she unexpectedly experiences her own first love."
    },
    {
        "title": "See You in My 19th Life",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 12,
        "rating": "8.6",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/cQvQ5Vuq8HSqpAnTaK7WC1ZbBbxnS_Hqj_XncptJeqWFIPJ6tF_UIwk30q5l7OCDB1wV6l6bHemxQtF-yk9-t1ju9hBhklh42D5GiSmCCGm70Qj6ZuJcK9j0P2iQTtGpaDVJgCVTNU2x5cmQHLHI9f8Ks8SZkkh51ArtBMVvyDqAsR1WdL8lAI6IqLDa2hN3?purpose=fullsize",
        "description": "A woman who can remember all her past lives tries to reconnect with someone important from her eighteenth life. As she searches for him, she discovers that love can survive beyond time and memories."
    },

    # =====================================
    # SERIES - THAILAND
    # =====================================
    {
        "title": "Mr. Kill",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 10,
        "rating": "8.0",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://m.media-amazon.com/images/M/MV5BNGFkYmZjZjEtYjg0Mi00YWZhLTg3YWQtZDE5NDczZjlhMjdlXkEyXkFqcGc%40._V1_FMjpg_UX1000_.jpg",
        "description": "A successful manga artist becomes connected to a mysterious murder investigation when real crimes begin to resemble scenes from his manga. A young police officer works to uncover the truth behind the strange connection."
    },
    {
        "title": "Dead Friend Forever",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 12,
        "rating": "8.7",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/pHUMH_Yoh-SpVcIzEs5c7d5oc0rM-z9zY4LCCpFSxS4-7oBZ0EmhzJWW2ODWj4B3BKx1uov7zjwfUCUi3M019t7TljaABiznqW7UFhDbnoZn2aF1ZIF8yoly4-dcZgd8bRrHhCCIxNQT84NBZ9PZIfGfrN0BEFbi18WaaCeF9c2Dt0Ceri_D4w4eMpy5A5iW?purpose=fullsize",
        "description": "A group of university friends reunites for a trip to an isolated house before one of them leaves the country. As old secrets and unresolved conflicts resurface, their reunion turns into a terrifying mystery."
    },
    {
        "title": "F4 Thailand",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 16,
        "rating": "8.8",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://static.wikia.nocookie.net/boysoverflowers/images/c/ce/F4-Thailand-new-poster.jpg/revision/latest/scale-to-width-down/1200?cb=20211203110206",
        "description": "Gorya, an ordinary girl, enters an elite school ruled by four wealthy and powerful boys. When she stands up against their leader, she becomes involved in a complicated story of friendship, romance, and personal growth."
    },
    {
        "title": "Scarlet Heart",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 18,
        "rating": "8.5",
        "type": "Series",
        "release_day": "Ongoing",
        "image": "https://images.openai.com/static-rsc-4/pAzsFz-xsyB0LQFjJLp2f6DaTvIh1Y8ofngXpNmcdQRgluaMrYiyzOG5VJzut7T39OV4eSUgbz1VpJKl_32fv2VjFUdO8LYuBsfpp01PKQBO1--TKNjJ14ZZDC60Qp0DTkyuy7_Fci-oolpIKyGKzzBIlk6b198raRvwRc3pZekm3Gh5EGvL03HfR26NnU6p?purpose=fullsize",
        "description": "After a diffihttpscult moment in her modern life, a young woman mysteriously travels back in time and awakens in the body of a noblewoman in the ancient Lanna Kingdom. There, she faces palace traditions, unexpected relationships, and a new destiny."
    }, 
    {
        "title": "Cat for Cash",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 10,
        "rating": "8.2",
        "type": "Series",
        "release_day": "Comleted",
        "image": "https://m.media-amazon.com/images/M/MV5BZjQ2YmUzYzQtM2IwYS00MjQ0LWFmYjYtYWNhYTVlMjAyN2VlXkEyXkFqcGc@._V1_FMjpg_UX1000_.jpg",
        "description": "Tiger, a kind-hearted debt collector who loves cats, gains the ability to communicate with them. He joins forces with Lynx to save a cat café, leading to unexpected adventures, funny moments, and a heartwarming romance."
    },
    {
        "title": "Summer Night",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 10,
        "rating": "8.5",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://www.gmm-tv.com/cms/upload_file/category/poster/a0384c5e8a4257b3aa038088c6c2380f.jpg",
        "description": "Lune, a quiet high school student, secretly starts dating Star, the school's popular girl. However, their relationship becomes complicated when White, their close friend, also has feelings for her."
    },
    {
        "title": "Mr. Fanboy",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 12,
        "rating": "8.6",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://pic3.iqiyipic.com/image/20260827/e7/e6/a_101368218_m_600_en_440_608.webp",
        "description": "Wan is a devoted fan of a popular actor named Nine. An unexpected opportunity brings him into the entertainment industry, where he meets Nine and his acting partner Third, leading to unexpected relationships and complicated feelings."
    },
    {
        "title": "23.5",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 12,
        "rating": "8.6",
        "type": "Series",
        "image" : "https://images.openai.com/static-rsc-4/A1kolMI6jR7gejXpO6IcBB-MDDQdGgUWDjmlKDLCsc_Y-g4NNm-ZPEr0mQ4_jM4siYT6mmFx1Orko1akv4YDv32zTMQd8bdEaOo2CJbeVNibkPZKy7h7qy6aqngP7q3vDrWe0pxFqqfv1_1C7DxDPsGsT0L_-0xnfXRzgMFIrs463sdTO8VKY12VONwgc0fz?purpose=fullsize",
        "release_day": "Completed",
        "description": "Ongsa, a shy high school student, develops a crush on her cheerful classmate Sun. After accidentally contacting her using a fake online identity, she decides to hide the truth while getting closer to the girl she likes."
    },
    {
        "title": "Pluto",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 12,
        "rating": "9.0",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://i.pinimg.com/originals/ed/9a/ca/ed9aca15f9cec6020f9b05ccc12a9a0a.jpg",
        "description": "Ai-oon is asked by her twin sister to end her relationship with May. However, after meeting May, Ai-oon discovers unexpected feelings and becomes involved in a complicated story of love, secrets, and identity."
    },
    {
        "title": "Khemjira",
        "country": "Thailand",
        "genre": "Series",
        "episodes": 12,
        "rating": "9.0",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://www.ais.th/ais-play-hub/storage/posters/khemjira-1a392/portrait.jpg",
        "description": "Khemjira is a young man who can see ghosts and lives under a family curse. As he approaches his twenty-first birthday, he seeks help from a powerful spiritual teacher and discovers a mysterious connection involving his past."
    },

    # =====================================
    # SERIES - SOUTH KOREA
    # =====================================
    {
        "title": "Jazz for Two",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 8,
        "rating": "8.3",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/3HofQICZdB4i3AR-0lpix0-rRiF2-s8LAu6Gevwa8mnXkcpc89hkD_o1eQp1O8HqPAKwYB209Xun0IejPviCuR45FRmNoy-lLvdJ3_8L96eBYPgU2mOkPSCV7or0jUDABohy4Ml8xJHInCzrPGEk4-WaxPZcRb2-xRzBKVTvSucxI3qpHiPE6ENRidr4J5Kd?purpose=fullsize",
        "description": "Yoon Se Heon, a passionate transfer student who loves jazz, meets Han Tae Yi, a cold-hearted student with painful memories connected to music. As they are brought together through their music class, their relationship slowly begins to change."
    },
    {
        "title": "A Shoulder to Cry On",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 7,
        "rating": "8.5",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/QFbT4-4CMmv_ZRSk_d6qqB10sePYrlNOQFeUJygj3HP-3D-VR7zWhAaB8O1vxfheMChuzndPI-aEB9d93I2QTbYq1-PBYaoR99d0BFX6LSy1r1woFokWcNHOkbOcc_bpALTFiqCKnq3CK8G_73Pyr38w_o_VxIL7HZxwFhdm4srC308yjh3ikrihntHk_N10?purpose=fullsize",
        "description": "Lee Da Yeol, a talented archer and quiet student, gets involved in a misunderstanding with the popular Jo Tae Hyun. Despite their difficult beginning, they gradually develop a connection that changes their lives."
    },
    {
        "title": "Love in the Big City",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 8,
        "rating": "8.7",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.justwatch.com/poster/321721948/s718/season-1.jpg",
        "description": "Go Young, a young writer living in Seoul, navigates love, friendship, loneliness, and personal growth. Through different relationships and life experiences, he learns more about himself and what it means to find love."
    },
    {
        "title": "Love in Disguise",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 11-12,
        "rating": "8.4",
        "type": "Series",
        "release_day": "Ongoing",
        "image": "https://i.mydramalist.com/gOyrqq_4_c.jpg",
        "description": "A former special forces officer goes undercover as a personal secretary to investigate a wealthy businessman suspected of murder. As they spend more time together, secrets, misunderstandings, and unexpected feelings begin to emerge."
    },
    {
        "title": "Teach You a Lesson",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 10,
        "rating": "8.3",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://dramawanderlust.com/wp-content/uploads/2026/05/teach-you-a-lesson-june-2026-kdrama.webp",
        "description": "When teachers lose authority in schools, a special government bureau is created to protect their rights. Inspector Na Hwa Jin visits troubled schools to investigate problems and restore order."
    },
    {
        "title": "Goblin",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 16,
        "rating": "9.2",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://i.pinimg.com/736x/3a/d1/41/3ad141c88cd04558525f915131680a96.jpg",
        "description": "An immortal goblin searches for the human bride who can end his eternal life. When he meets a cheerful young woman who can see spirits, their lives become connected through destiny, love, and supernatural mysteries."
    },
    {
        "title": "The Glory",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 16,
        "rating": "9.2",
        "type": "Series",
        "release_day": "",
        "image": "https://images.openai.com/static-rsc-4/IGqhakTuOuQ8ovs_ij641414vlRLR9WKVznZ3njF2XPxOEDk8YAIJvUhPTP1xQq5q7FTUFay6opKVXAD4wC3kCrjqbM4uUKC5NKShS-xibg539_Q4yGFsHHjAtbyyf0WI-t3HLkAzBbyPVG-2dwMUpmJAb4i9--v4dseyFm51aYMmHVEMVJ8smewMOPO4WaA?purpose=fullsize",
        "description": "Years after experiencing severe bullying during her school years, a woman carefully plans her revenge against the people who hurt her. Her journey reveals secrets, complicated relationships, and the consequences of past actions."
    },
    {
        "title": "When Life Gives You Tangerines",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 16,
        "rating": "9.5",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://image.tmdb.org/t/p/original/4YKN1Q4a4eOVhBXy50XlbRx9Qbg.jpg",
        "description": "Set on Jeju Island, this heartfelt story follows Ae-sun and Gwan-sik through different stages of their lives. Together, they experience love, family challenges, personal dreams, and the passage of time."
    },
    {
        "title": "Bon Appétit",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 12,
        "rating": "8.0",
        "type": "Series",
        "release_day": "completd",
        "image": "https://m.media-amazon.com/images/M/MV5BMjUyNDg4YzAtY2Q2Yi00NWMxLThlZmQtOGUxNjE4Y2QwZjRiXkEyXkFqcGc%40._V1_.jpg",
        "description": "A heartwarming romantic story about two people whose lives become connected through food, unexpected encounters, and growing feelings. As they spend more time together, they discover that love can bring happiness in the most unexpected ways."
    },
    {
        "title": "Tomorrow",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 16,
        "rating": "8.8",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://avatars.mds.yandex.net/get-kinopoisk-image/4303601/2e688018-1666-4253-af74-a5e91b2e4682/1920x",
        "description": "After an unexpected accident, Choi Jun-woong becomes involved with a team of supernatural grim reapers. Together, they take on difficult missions, help people facing challenging situations, and discover the importance of compassion and understanding."
    },
    {
        "title": "When the Phone Rings",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 12,
        "rating": "8.6",
        "type": "Series",
        "release_day": "Completd",
        "image": "https://images.openai.com/static-rsc-4/nfPkNJpdOmRHCZu4aT3X9MmzrciLzFOGadvi82gUAnekE-37zsJfKKmkiK2RErGmfCW8RLjyrlzyWYcOUYtz3btncoJHcplaij_fu5Sy4uhj5Cg4HC-Scs_0k8KqVYeLlDz_DOjI7RjK0EtYrti2LAhFVAyQ2sIrk5eDsoL7AlAaLRgMnJtBuP1R-Qp2vsYM?purpose=fullsize",
        "description": "A seemingly distant married couple finds their lives turned upside down after a mysterious phone call. As secrets begin to emerge, they must face unexpected challenges and reconsider their relationship."
    },
    {
        "title": "Marry My Husband",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 16,
        "rating": "9.0",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/yLn6SXucjvqyF9UwR2vhG7JmCZS2ozHH0YlCda7OEfs_uFSZ-ZLOquw9sS1spJ5C1NqSON1Bsczi9k-7dS_6rGaD_3ETHF8T4tFUPFXEIXzbr5fxY8wIjA18gq-0wK_TtSA3C1U-8IZEQNwzaUCsbHcKvRdRFlMAQxoY06y-B7v2iq9eWRiKVItxnQmN7nK7?purpose=fullsize",
        "description": "After being betrayed by the people closest to her, Kang Ji-won gets a second chance at life ten years in the past. Determined to change her future, she creates a plan to take control of her destiny."
    },
    {
        "title": "Business Proposal",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 12,
        "rating": "8.7",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/17ghWln9_Jc7H8Z3GtXGLNHzcVttXm7K3IvLjXO5W3M-ys5_e_zO8LI_rZZ4fhD1TWONiIL4nE14yyd1SNShIKboQfmXHJaBfxHgoAoXc3DPbI7SyIKN6T_KLqWrTLkwX7PKpDzEW_WxQOzDy-dICUXdux5uTkoZ9WCdaJ4Gr8Mb98Z--Xa1lIvKYpOjphrZ?purpose=fullsize",
        "description": "Shin Ha-ri agrees to attend a blind date pretending to be her wealthy friend, hoping to scare the man away. However, things take an unexpected turn when she discovers that he is actually her company's CEO."
    },
    {
        "title": "Friendly Rivalry",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 16,
        "rating": "8.8",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/a6EN7-Fsvzjrew6Ise_uVUvyjm4m_s_sFnTnqhDak8pgez6ycCjCMG-mw-JU-M7t8BvsLF0l1M-_np_o1n-AnzGZJsLo4ITJZ7EzTK91SzE8Hj_j81w45Q4bH2p2pl9CVJTkTWh-kB7QS5Xyw7qM-uM74V86RL66wqdJ3IkUUtxrKDFrbQHyH_NiR3KjvHPd?purpose=fullsize",
        "description": ""
    },

    # =====================================
    # SERIES - CHINA
    # =====================================
    {
        "title": "Stay with Me",
        "country": "China",
        "genre": "Series",
        "episodes": 24,
        "rating": "8.8",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/9kt3BfUhhpVrAq800uhioAJI9b6-IelqlcU0C1ESvHbZRq_7ONar77d5_qdhwQelotr-WBjIdWGWlN7nlyjiK8ewba0ZoT9OE1835vkZG4wHfA68vk7ypb-JpPGgfMylZb8yr8kRrJOu_fHLC4X0j1c5KNspuBfzO7E6Wlhvoe_dAkaGjIW-mTUjlArpEj-N?purpose=fullsize",
        "description": "Su Yu's quiet life changes when his mother remarries a wealthy man, bringing Wu Bi into his world as his new stepbrother. Despite their different personalities and initial disagreements, the two gradually develop a deep connection."
    },
    {
        "title": "The Untamed",
        "country": "China",
        "genre": "Series",
        "episodes": 50,
        "rating": "9.5",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/7HFtSYvM76xXES43QzTq8NcbbGDCkXhcHEnYJ0-e6dzRdwBsiohGs1AWGAw7wAO7aWHQtq_NZgPZRXsQNlgTq82lpqCyBN2RKtUISNTgTq5M2Gioyoy0EUuxen4hW9VJXlEUdJ8lQBID2WGCwYWWC_mqeTlT1hrK8da5sy8i3MpVNOIKIZvM8c1ibZCVYwr7?purpose=fullsize",
        "description": "Wei Wuxian and Lan Wangji come from different cultivation clans but develop a strong bond while uncovering dark secrets and investigating mysterious events. Years later, they reunite to solve a series of mysteries and reveal the truth behind t"
    },
    {
        "title": "Addicted",
        "country": "China",
        "genre": "Series",
        "episodes": 15,
        "rating": "8.7",
        "type": "Series",
        "release_day": "Completed/Cancelled",
        "image": "https://images.openai.com/static-rsc-4/jEHJv0pLBoFu1kr2Pu8u8ae03DvEtA0Z5qEFGJXA08GOTbIz4kzhy_M9xcQscohBYA3yBB2-IdQSoTN7ghCjRz3ZD1MxXsqMeNug6WortYmLDVpQJyfEVzx1O7sjK8XbMlvMJ1NBeJP6MZl-XWHCzQ4XnyrejK_RMTED5NZUS49DFzDp4zE51GWHfI2ywpwo?purpose=fullsize",
        "description": "Bai Luo Yin and Gu Hai come from very different family backgrounds. When their parents' lives become connected, the two boys unexpectedly become stepbrothers. Their initial conflicts gradually develop into a complicated relationship."
    },

    # =====================================
    # SERIES - JAPAN
    # =====================================
    {
        "title": "My Love Mix-Up!",
        "country": "Japan",
        "genre": "Series",
        "episodes": 10,
        "rating": "8.8",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/iqmvowSv4jg0i60XYc7pRMIiNfaM9i1Ed7-qYaWKkzp1oIIAD76R797xPJmJmVA5BGsCQHWDLuSRUKVtSiXBmYI2AK2V0t53pnnb6I78Xp45Dsm4CzCKF-09jzo-oGRSK0VOEbKFtGEoqhSqt_o3PRFkIfGj9OAeg364nTln1QWfpECx9jWzgnzJpvt6Cwry?purpose=fullsize",
        "description": "Aoki accidentally discovers that his crush has written another boy's name on her eraser. This small misunderstanding leads to a series of funny situations, unexpected friendships, and a sweet romance between classmates."
    },
    {
        "title": "I Cannot Reach You",
        "country": "Japan",
        "genre": "Series",
        "episodes": 8,
        "rating": "8.7",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/wHO6m8rXpOKJyF-5Lubq1Hbd4qr3y7psql9E4sB2X0hbwJbxGWFH8oiwp0V2-c2yejPyo7kL3u8wiXxhrPkfiq_ZShWgSVmVeWekZxSCYpKuDLWhwtSQoNaC2pf7k386_TIhP-Rm-EjLPpw4DOdzsXUooTwarucKRv_SpYeLVWJEwDarrKn9D5pjqYdlSRxC?purpose=fullsize",
        "description": "Childhood friends Yamato and Kakeru have always been close, but their different personalities make it difficult to express their true feelings. As their friendship begins to change, they discover what love means to them."
    },
    {
        "title": "I Hear the Sunspot",
        "country": "Japan",
        "genre": "Series",
        "episodes": 12,
        "rating": "9.0",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/Y259BzxK5wqyFkC6UgA2inejJFkrOphsSK-VLzDEVz60tpdhz1sTnuBQleoZg5VE9S1kOHQdyp4qnGxr3eEchONqAkKjSEAbBO7DzVomvZH00FhDhmXrQ9FxN0HFn1zuYkt5DHdjDRee5rDke9GENnE2Ffgh5dKtSiwT2e-Q413CXtW5qdjPlPEU4_IHo8u9?purpose=fullsize",
        "description": "Kohei, a university student with hearing difficulties, struggles to connect with the people around him. His life begins to change when he meets Taichi, an outgoing classmate who offers to take notes for him in exchange for food. Their friendship gradually grows into something more."
    },

    # =====================================
    # MOVIES - THAILAND
    # =====================================
    {
        "title": "Taklee Genesis",
        "country": "Thailand",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.3",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/S65vN7469ud0Ri76vMOb56tJ5bhI7i77p6T6vBnM3IlX8fHB4ftWa1owtGaCQkKPWKxqIOz-Jz1PfbSIxQU7E-zgi-OSUCDx9HY8BXZ4ykAUCxkKSskG2dqqmJzCWhrw1t0lHRdcCdaeXQ67XdHJgmRPS4IDnFNiYuWzzLIsEsyE9J-qLCIvIrdzKYfNPqAb?purpose=fullsize",
        "description": "Stella returns to her hometown after many years and discovers that a mysterious device called Taklee Genesis is connected to her father's disappearance. Her search leads her on an extraordinary journey through time and different eras."
    },
    {
        "title": "Shutter",
        "country": "Thailand",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.5",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/1_GKVRG7m-DGlkksSUZgOahhKQeDtgloxqkoimPE0nxU3XlRMpA-QEeV8aSEx56HIoYs8ic62T1LvKbttC4Pb-ssmthRx_nTLfAVzsRYIOio2uG6JuqUnbhT9jfp1a6J5IaHKP5hDZk_RAxXSoujbx_bAjA3htVAkrCoDNE5cLvQPlKgXUkg3JaeLjHFeB89?purpose=fullsize",
        "description": "After a mysterious incident on the road, a photographer begins noticing strange figures appearing in his photographs. As he investigates the unexplained images, he and his girlfriend uncover secrets connected to their past."
    },
    {
        "title": "How to Make Millions Before Grandma Dies",
        "country": "Thailand",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.5",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/xwZFKPvSzYa2-PJgYfTytyOzp-N7jaG0Tt5wk_Po6xaOyLEIGkCMgw0O9ktIFcJKO4nYcjxfm1RqwSbX1J14mVp1jMMmhZXrrJGFCed890SqnywSkXACRfeyOTBfNYVmXgyohOJXOw9Y97izvhbeaBTPne60lRs3w1s0dWE2jcT77A9BNxN9yURwBC29U3Ia?purpose=fullsize",
        "description": "M decides to take care of his sick grandmother, hoping to inherit her fortune. However, as they spend more time together, he begins to understand the meaning of family, love, sacrifice, and the value of time."
    },
    {
        "title": "The Whole Truth",
        "country": "Thailand",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/jnYzVXIHhOZnaMi--7MyT4AbT92GsCXpCCZ1EuhoIsZoyCR-TZ4pLNv6udufs4usywP78llucio_sG0ZVtssXFwPlban4Y3vF662ZPorHcaDKmvgjS9A_P7-n1LjYdnFa4B8tyG1xnBNE1qAlkuu2GhQa7LF-V_zTauBIIJgEci9ns5INNDOtjcnM7mcJKCU?purpose=fullsize",
        "description": "After moving in with their grandparents, two siblings discover a mysterious hole in the wall of their house. What begins as a strange discovery leads them to uncover disturbing family secrets and hidden truths."
    },
    {
        "title": "Hunger",
        "country": "Thailand",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.5",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/MeR4iIq8UKqJ9VLnVKMUMjz8VgEOu8m2FbZeF6zwX3MS9Xlyy-Hk7ofrlMwvmai32tPqcSqeqqbwRY464O1gZG1q_oQEGWnIVtSuNuKSmlugqIvDW-knuwDGyQOvG5zLN_cfNH32Y7ltLMRgLcErbnLZN9zb9J6AmlRAST-HZS8VBsXDdqOTI88UYvvxmCIh?purpose=fullsize",
        "description": "Aoy, a talented young street-food cook, receives an opportunity to join an exclusive fine-dining team led by the demanding Chef Paul. As she enters the competitive world of luxury cuisine, she faces challenges that test her ambition, talent, and personal values."
    },
    {
        "title": "The Paradise of Thorns",
        "country": "Thailand",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/FCJH4jwTyBxWeAgSBFP06wCtVoCa3LAOFuY9nfxc4ATZuvfuRAkuZt_KY6zyPLPkJaQnV3lFXmQ5CgvrSFAAbAi9OdOS0mvx8oauUnveFpJ8ibJCdg31i--P6ejjkKk8iq7e7HdWmbAaxy9AbVrJ516TPuXsVp09S39N2jtx1YC5U1x6Nn8SqITICWpQBl4U?purpose=fullsize",
        "description": "Thongkam and his partner Sek work hard to build a life together, including a home and a durian orchard. After an unexpected tragedy, Thongkam must fight to protect everything they created while facing complicated family relationships and questions of love and equality."
    },

    # =====================================
    # MOVIES - SOUTH KOREA
    # =====================================
    {
        "title": "Train to Busan",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.2",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/aypZ3jbuvpHWtKcimBI0m402Z0ItZImhdaouyTUjAZmp-NtI28utdpWNelkmiyI0oSYBalcb0BxTcfh-3D6SHljXPB18IjcOncYXFiYhevUPar4QIey3owL9AWlCmWW1SChdmnLcWLqr12rT5V_U4KAehPLHO0J-rEnsMp2GFVkEG3wUEbH_BX4wcyWkmL5a?purpose=fullsize",
        "description": "During a sudden zombie outbreak, a father and his young daughter become trapped on a train traveling from Seoul to Busan. As the situation becomes increasingly dangerous, the passengers must work together to find a way to survive."
    },
    {
        "title": "Parasite",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.5",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/jDQ477VW0-QLApfUONVpGA4rRyfmrByeKCshCe92valGPgobkfzGjz0gCaujHaR7kzWTjc1yDzEIPRwl67XL1vy441cjyIr2QceJqgLphk0zoFZ2F8d8Z6aJ-5OHFsSVr-17XaWPknf4HLNpJW8qpU5YaHJnMYa0gBu0EPfNdU5JlrhWd-m8oZUIacFq1Jfo?purpose=fullsize",
        "description": "The struggling Kim family finds an opportunity to work for a wealthy household. As they gradually become involved in the family's daily life, unexpected secrets reveal the deep differences between their worlds."
    },
    {
        "title": "Colony",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.5",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/sIGM2VuC1gclgxo_7beszxgmCTC-uwwwvE3xUmWwueVSbytR-KPIQJR95SghfrmvT76n-kjBV-6ZNkjdGJ_RwwS082ML3Erxy-G-gLnA9BLBXT9odQksFTroneb6CWUC7QOKlCiFNast7wRO94QtTYsd3RWs2htJZKKCJO0PN2SJzZMeQX7wLdTOmdTR_W3-?purpose=fullsize",
        "description": "A mysterious outbreak spreads inside a Seoul skyscraper during a biotechnology conference. Trapped inside the building, a scientist and a group of survivors must find a way out as the infected begin to change in unexpected ways."
    },
    {
        "title": "Gonjiam: Haunted Asylum",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.2",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/g9DhnAKMXRqX6VeaSvG7ryZ4opVII-v2T3n0ZgsglbuAOU2G0VQU2FbsV6Xnq7gZ_Ma8TpKaiiJ86I48GujtrCRc4QwYgCplYZxJ9QFiLHUVQ51Ni1-O5eAK9PrrqhdJAa0wVlR_T4K3zxae8QuCN6jaD5NSK5nk3R1ng0hUoTMhSRVOUy_cTmEzOAoyL3C9?purpose=fullsize",
        "description": "A group of people running a horror web show decides to explore an abandoned psychiatric hospital during a live broadcast. What begins as an attempt to attract viewers turns into an unexpected mystery inside the building."
    },
    {
        "title": "#Alive",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.3",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/Ega5BjPXwHeYLYtwMy6A2895Mm7zfgmGRk1PiSfsBURjN6LFutQlYvAeaxAA9q5hR5mmiARngZaMiL1m6r5CTgA1Ljmo7l0zmELojlvQTtxCtrHS4e055BLDaUVeBzZtPl5z05svaFUPUE_ptxWLxCoCmxArfDO9ae-o8fzl_CFmb2deADI1-r0azr5CZqbo?purpose=fullsize",
        "description": "A young man becomes trapped inside his apartment when a mysterious outbreak spreads throughout the city. With communication systems unavailable, he struggles to stay safe until he discovers another survivor living nearby."
    },
    {
        "title": "The Witch: Part 1. The Subversion",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.8",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/MtBBnAcO1wiET51ngUfYq40oku47VIqYNqaWf9g8CR9VLzu7AxipbWc-J2VidhMc6qUCCeBrPXj6C8DRg5yodrZTKr_RRP1HkEyEJlKcE_KY2LOeSrODDSt0u_MWfu-qWG4dE5ENFKfO3k128MmoYKW0g176HeswYFLqDuZ19LmLUl9VqGYpeISxQn9Zm_us?purpose=fullsize",
        "description": "Ja-yoon is an ordinary high school student who has no memory of her mysterious childhood. After participating in a television audition, people connected to her forgotten past begin appearing, revealing that her life is not as ordinary as she believed."
    },
    {
        "title": "Along with the Gods: The Two Worlds",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/gjnXcfF_oRFNYWDD-PWX-N3qkw3G0AG1XkzwGKAWTJJEDdmPkh5UJYF9g87M5XZzByaYdaPEXBdmTE8DLTBelXGwdYU1TuZzPtTFJs6p56FCcLEsBjabtuXNNZcBDqyMUt0INxVCI3pj-ARyJmD2qD2fYS253TJy_TJq8tX6cWm6x5LJRxBHGoN5ArFFT22Q?purpose=fullsize",
        "description": "After unexpectedly passing away, firefighter Kim Ja-hong is guided through the afterlife by three guardians. To earn the chance of reincarnation, he must face seven trials that reveal important moments from his life."
    },
    {
        "title": "Peninsula",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/3gyz39vfAKKUDUN1nnAdphY42PZVv3hnGqVvRToZMV-0lwqN5sxijb9k-RkJ6trAO5LQWXrX396HnfiQdKBZCJgalWnOzP_GSn7FbGbB0_-9-tdvQU_rB4C4TH3S8K1DNJtfcrd-0upGyRtSCCwnJ_1K7c9PYNfO8gWH3ZtzOWHRx0RXFRmmyuEuQugd6hFM?purpose=fullsize",
        "description": "Four years after the events of Train to Busan, a former soldier returns to the devastated Korean peninsula on a dangerous mission. Along the way, he encounters survivors who may change his understanding of hope and humanity."
    },
    {
        "title": "Love Untangled",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.5",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/DLvMqha7AGyF2DiHQMQTH4F3BNrQxmUT_3QhvoeA9snnJ2wX5hqgRtwPDe1EymdQjhQ6XvvEDMkBo1PV5EpbW8L3gu7sfAo1JgHFRqI74JFYHUc7UJCXrosczMho_rOlb7sz8MXZNIS-ppgEacRjXlrYaGmrgVkdegGF74xbRxqOXa2IinM4YdedFYcejj2y?purpose=fullsize",
        "description": "A teenage girl plans to win the heart of her school crush by changing her curly hair. However, the arrival of a new transfer student complicates her plans and leads to unexpected feelings, friendship, and first love."
    },
    {
        "title": "Kingdom: Ashin of the North",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://asianwiki.com/images/1/1c/Kingdom-_Ashin_of_the_North-P2.jpg",
        "description": "Ashin's tragic past reveals the origins of the mysterious resurrection plant connected to the events of Kingdom. As she faces betrayal and loss, her story becomes an important part of the kingdom's dark history."
    },
    {
        "title": "Severe Hypnosis",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "7.8",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/tlJMV6_K9xetAAF0KCP05_MVa9Fs5ilawp-QsfL_OEBVtVRlIQR0dQ5-SjqHqMVV61PI_ghQaKCd4RWP9QeGX6AzOB7v-M0-g3-lijnUuVcbjaQCgMuSc4qq3MEC6KXDO50jwJ2NEKZXFi_IE3bYQbMK7LvFuSaQFkeSDEAxhFmczZ13dSZ7xoxYTSDQsCP0?purpose=fullsize",
        "description": "A university student becomes interested in hypnosis after meeting a classmate who uses it to deal with his past. Soon, he and his friends begin experiencing strange events connected to forgotten memories"
    },

    # =====================================
    # MOVIES - CHINA / TAIWAN
    # =====================================
    {
        "title": "The Yin-Yang Master",
        "country": "China",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.3",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/qdrCGNYd4QwRG4DncLLy8-gwdgAbwsSsFdWC2WbFQZZ_lRDnqn-9Jo-3oFwWjaHtNhnnjluFUxwmcLY8N8Rs3a2hKiHlBKURti2327_uR8YzpO2m8MIvEhW0ZSunargChRCLQTiWLq7npEK6TC1IsjzoIimb3CXh1BN5ec4BBckxnmZyV91jXJW3Z1TDFym_?purpose=fullsize",
        "description": "Qing Ming, a powerful Yin-Yang master, becomes involved in a conflict between the human and demon worlds. Alongside Yuan Boya, he must uncover a dangerous conspiracy and protect both realms from a supernatural threat."
    },
    {
        "title": "The Shadow Heist",
        "country": "China",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "7.8",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/1z4Mdud86272nLOP5OsUdlAFQVQrg-lqgI_l3-SdT_9dqj7dpLnhuDp1zj0Bet8M9oFho_5AfqvIVqkRjd3jN0Uj8bEvA89AaFu3c1H4OU4cBLmMHynG9kEfyptCr_MGI-flDvq05coTOH8gTYRrjekyOE-rO5RE2l0H9V_S5qYnY9rhs6s4Bbu-u4kMr3GX?purpose=fullsize",
        "description": "An unexpected accident traps six people inside an immersive escape room facility. As they search for a way out, they must solve clues, understand the mechanisms, and work together to overcome the situation."
    },
    {
        "title": "Jungle Savage",
        "country": "China",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "7.8",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://image.tmdb.org/t/p/original/xGBGHaFWEwWcDB5KZprWBqv6fjr.jpg",
        "description": "Chen Luo becomes the main suspect after several mysterious disappearances in a village. Determined to prove his innocence, he leads a group into the jungle to investigate a local legend and uncover the truth behind the strange events."
    },
    {
        "title": "Us and Them",
        "country": "China",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/2o-Yov-5Rc9piGKMhZsJxuR35DGNE5QXL1TFdWuXh9ykq4G7VZX34B2dhUJP3BwZ_GPAbD0dXGPniXBA9PJjhq-rThS6iC8holLgqlt-0i9lhxM3UmPPhkIf_TN9G73jPGZMkme7j5yfgNdT5eid9M05gjb883bMULKl4lvRrbxzdWuMc6FnXfOXvsvrnxOt?purpose=fullsize",
        "description": "Two strangers meet on a train and gradually fall in love. Through years of memories, misunderstandings, and personal struggles, they discover how their relationship changes as they grow older and follow different paths in life."
    },

    # =====================================
    # MOVIES - JAPAN
    # =====================================
    {
        "title": "Monster",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.2",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/OUrOADVFG7CEWmHrn3pjfJCf7DR0HtFUikVgdhtvs1AVbBHLlLxyzA1s8u5SCOToGd7GUco25EpuZtj2dlVzqe3MB1m9XsvWJseAFgUZH6ptWXXbZ-mcyQwEI5kzJ1QVVcUl4tNTNjcoXLHrxf_u53Pzli4X13Zg7Pu1MRXM516eCIYwWnmk6Nb4bqirMQhJ?purpose=fullsize",
        "description": "A mother becomes concerned when her young son starts behaving strangely. After confronting his school, the story unfolds through different perspectives, gradually revealing the truth behind a complicated situation."
    },
    {
        "title": "Drawing Closer",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.2",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/H018zEE9aJAT3KzRbseNY3sKpPxDYVR-WhDlg_RtpSx5j4DEhHPL-nxS0dkntxRhW7QQmQWOlQZ9AwRw38xEF4LHW9Zib1wmK87XaZiYOuY2ohZ4tCZ1vEgHynPDLI8hIm5WIZikYwWH3AVgARcpH-5gOWeUHzvo50sXXaaKT2ZjOBA7GziRycmRBmJRyvo7?purpose=fullsize",
        "description": "Akito, a teenager with a limited time to live, meets Haruna, a girl facing a similar situation. As they grow closer, they discover the importance of love, happiness, and making meaningful memories together."
    },
    {
        "title": "Bullet Train Explosion",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.4",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/x6lSN3nsYe6drvE9WIeu_gZpLLRwXZIsSk7343TThPLaFANFOtElRXlR8ZI8B5fP64FWTn8kmaejyNsGqi4GdqG9y4oQY4s_qXDDZCKSy_HLBod11CsLUCp8FhT92xA4SH1UDuz5NJbhZ8WPo3JczuD--1yVtCkleHFeHneKhn2otMjuh3TerZ901hznOXfg?purpose=fullsize",
        "description": "A high-speed train becomes the center of a dangerous emergency when a bomb threat puts its passengers at risk. The train crew and railway authorities must work together under intense pressure to protect everyone on board."
    },
    {
        "title": "Kingdom",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.8",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/Kvq6BFzp7_cGaUyaFeowgra4xvGIBI-T-EVGbmy4GGDsCNPGpBN0aH-6GUoxLWJdwIUiVf-Ma8Ps7EsvxtTVvW2HZBWTj_bgD0VcMJV2PAkkg76YsnPcEu8AYEsiklMEf6mnN8eEI50yTERCkmMukDrW81hTeBktqM0eBSHtQopWfBGe5EZSYw7uzt27naCd?purpose=fullsize",
        "description": "A war orphan named Shin dreams of becoming a great general. After meeting the young King of Qin, he joins him on a journey to reclaim the throne and unite the warring states of ancient China."
    },
    {
        "title": "Demon City",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.2",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/OBj4Nzl3qcZLSmfsNfA3gmUQK5No_Px69RWQdaqiIJzNjafTksuJPmYwX0NN4ayemKv42tcUrpMUBFtX5RegSGEaGZZP8DcJzVnxg72En-c0Jmc002ISc2JzNNrV5S0aQm5tnm6aAgtBK8nk3iAN-m3hJXYetiesZCTB3vXeIeQZj3QCl_PgVf4F1pO6BBTc?purpose=fullsize",
        "description": "After being framed for the loss of his family, former hitman Shuhei Sakata sets out to uncover the truth and confront the organization responsible. His journey becomes a dark story of revenge, secrets, and unexpected revelations."
    },
    {
        "title": "River's Edge",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "7.8",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/hSwvQm-QgzjU42jHtADgXXbbiSqYuVrVdNKMX7Xa4WuWNuWzJELxht3pcXreYhLdEoepf0dnpgjB2iHXZ0_DyvG_2ESl5_BqWegb6Wx9KwLaI-HFAbvjYerfGtvznKeIExb_gR8KXpU3p4CmNbXjAcg9PTUa7BIpq3kCp3rbawOmy8-aGqnSPqNgnBNSU1-V?purpose=fullsize",
        "description": "Set in 1990s Tokyo, the story follows a group of teenagers dealing with complicated friendships, personal struggles, and hidden secrets. Their lives become increasingly connected as they search for acceptance and understanding."
    },
    {
        "title": "Liverleaf",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.8",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/1z4rBsB0qHpmBCbbZbOCDyWyMIm-fOn4-rrofnMuVBzBsssMUXFRNKRXXNQOtKSo9YJdus-F6m5nk0woWLKvJ61uEtQq2zdKo4rv0dppsL2LhX8cJfRavbqWY3B-W34sjXRF0KBEmINe9Ai7ftByInEgqu_8Djrxpj9LBJibzExHOd8zbf7X0Ydmk4vNMAKI?purpose=fullsize",
        "description": "Haruka moves from Tokyo to a rural town, hoping to start a new life. However, adapting to her new school becomes difficult when she faces bullying and discovers that the people around her are hiding complicated secrets."
    },
    {
        "title": "Love Me, Love Me Not",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.3",
        "type": "Movie",
        "release_day":"Released",
        "image": "https://images.openai.com/static-rsc-4/-2wOwsBEbVIIaT3kYUyKqNvapodFW9o6JidgU8Gk6EiOndiLnipEE9lv85dFpDzxKh-_sdhu_Pmz9TsVWxEobSVxo28UFMK3XGSIuOyCv-VDMbg0_RVpCOD7WD7Hpo0MWCBwi8HgsicRHztC_4valOVwScN8Y2q99j2DcAkSnRk54Loj5EJMW5mzAusnsDqa?purpose=fullsize",
        "description": "Two high school girls have completely different ideas about love. When their lives become connected with two male classmates, they experience friendship, misunderstandings, and unexpected romantic feelings."
    },
    {
        "title": "Inakunare Gunjo",
        "country": "Japan",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/KjUr5NPHev9YA2u-75rtPZkeN2OD-xwAEeJ0_AcJCCo4yFbThDbjDJ1UZ4A_Lu35YIjrUda2w0DC5o7_Cd1Xno9ewRVKL-XLj3l3FFxP2oK6O3cxeaVCHQdFN6-qxcKxUy1G4idEqnT7EAHbot-j6zi9uaJh6rShkxj9ithuzqMv25-U0et5mj35SFEvAvlS?purpose=fullsize",
        "description": "Nanakusa arrives on a mysterious island where people who have been abandoned are sent. His quiet life changes when he reunites with his childhood friend Yu, who is determined to uncover the secrets surrounding the island."
    },

    # =====================================
    # SERIES NUEVAS
    # =====================================
    {
        "title": "Love on the Edge of Divorce",
        "country": "China",
        "genre": "Series",
        "episodes": 31,
        "rating": "8.3",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/pU8VLGXhJY_33Wiwg9b73t5FiJ7doV-sYnmobkoI_iTk1h7ywmf5UBoH5AF4HVFTCw_qCC4Ke1nuERx0ML4sqTwAIi86cpM-prv6B3SfTTGa_cXSdAqcirZ6b22NAdHLUnIcxOS8TL9GH9EH3hlvVVr1UznfuKH8i1mJPPr882EvH4M38iUaVHIzL5rOw1Sq?purpose=fullsize",
        "description": "After years in an arranged marriage, Sheng Mian and Fu Yancheng decide to divorce. However, unexpected encounters and hidden identities complicate their relationship and give them another chance at love."
    },
    {
        "title": "Hidden Love",
        "country": "China",
        "genre": "Series",
        "episodes": 25,
        "rating": "9.2",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/satn4hWKrjBWfYDmHhDuB4wvRsv6REfopfONXOCnuNj7r70GOnk5IhVBZHGj-gYptuDlCub44t2ss8H9kV6Lm5SS44IDmvZE-05RMQCVAFMrnzknzpA2owVDpwG3KSxLPd7pHMY-ZyQ7ASfkOWR29kQ7zqB5C4G09cA7mDLSeZmdGt9hGIi87QZyzA_a4qUW?purpose=fullsize",
        "description": "Sang Zhi develops a secret crush on her older brother's best friend, Duan Jiaxu. Years later, they meet again, and their friendship slowly turns into a beautiful romantic relationship"
    },
    {
        "title": "Squid Game",
        "country": "South Korea",
        "genre": "Series",
        "episodes": 22,
        "rating": "9.0",
        "type": "Series",
        "release_day": "Completed",
        "image": "https://images.openai.com/static-rsc-4/QGAshNb0ZweBqfdr7gnOdQswef4HJFVApcrKvDvMhxDqyxmas77wTaKohO_JRLAgRrcQ66GLqbtJcEvIncn6yw8YT1cCVnlaVRPbfod0y2FArZIbhW88VFC45DS46n0WvL2wl6T_uUO5VmhWvPehTyNGkXMz5Z3BR1p1VLgt1CJ9L_ZiOxfwSjjSDR63_up3?purpose=fullsize",
        "description": "Hundreds of people struggling with financial problems are invited to participate in mysterious competitions based on children's games. The winner receives a huge cash prize, but the challenges come with serious consequences."
    },

    # =====================================
    # MOVIES NUEVAS
    # =====================================
    {
        "title": "After Sundown",
        "country": "Thailand",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "8.2",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/7FG7v3ha9yiSBi9EQsixHvaJ36c8zW-nXkftuUn3osaZockABUnZV8Ur50rjrPTAUbR0y62wf0owoqDjeO_GiQT_dk06uIWqKltRbAZQQuEAz1NEIYpsdOLXB290A595dXRESDfjWuLRqV25RxLdTb9zbLpQtquSFwZ53Z6XbdLXYcrHnShv3uIZGg9PlpfX?purpose=fullsize",
        "description": "Set in 1960s Thailand, a young man is sent to live with a wealthy family and becomes engaged to their son. As strange supernatural events begin to occur, their relationship becomes connected to a mysterious curse."
    },
    {
        "title": "Exhuma",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/XO3qx_MOuFn46Haq5CzSRy5k30vPllDwCohRbkedEIJ0ZK2OLLsRKMQmeej6y6r5x1GhusEOVZtDMAV_yxkLORkt1NIz7Tn9uSK-LOlNvRnv6ZWsn67Qui3xnIzOUUl_cT1ss_89W884TET8pDHkagOKaWKIdV9sCgtZr8ilxoZeAsxIxLAtQU3d84yE-16x?purpose=fullsize",
        "description": "A group of specialists is hired by a wealthy family to investigate a mysterious supernatural illness. Their investigation leads them to an ancient grave, where disturbing secrets begin to emerge."
    },
    {
        "title": "Forgotten",
        "country": "South Korea",
        "genre": "Movie",
        "episodes": "N/A",
        "rating": "9.0",
        "type": "Movie",
        "release_day": "Released",
        "image": "https://images.openai.com/static-rsc-4/kUDgB8w0-L6YzzHlV6fjFH65Lg-1nFprkRoGDVCS32XwX7Ls1MZcmocKzt1tRCuWIrJIjO1Io-oLfBWhL2Lhs7C_4cnvTHVhQuJHwxxDsS2iEJuHzj66OrsEiak7Of1MC15YJRJYVcBYqyfuw9T7KdskJ14Q5RlPf36AGFb4w4vETTXiQoViMMa18bH4FO08?purpose=fullsize",
        "description": "After his older brother is kidnapped and mysteriously returns with no memory of the past nineteen days, Jin-seok begins investigating what happened. As he searches for the truth, everything he believed about his family starts to change."
    }
]

# =====================================================
# MAIN
# =====================================================

def main(page: ft.Page):

    page.title = "MyDramaShelf"
    page.bgcolor = DARK
    page.padding = 0
    page.spacing = 0
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(
    scrollbar_theme=ft.ScrollbarTheme(
        thumb_color="#16587B",
        track_color="#E8E1D5",
        thickness=8,
        radius=10,
        thumb_visibility=True
    )
)
    page.window_width = 1200
    page.window_height = 800

    # =================================================
    # LOAD SAVED DATA
    # =================================================

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            saved_data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        saved_data = {}

    favorites = [
        drama for drama in DRAMAS
        if drama["title"] in saved_data.get("favorites", [])
    ]

    watched_data = saved_data.get("watched", {})
    reviews_data = saved_data.get("reviews", {})

    current_section = "Home"

    # =================================================
    # SAVE DATA
    # =================================================

    def save_data():

        data = {
            "favorites": [
                drama["title"] for drama in favorites
            ],
            "watched": watched_data,
            "reviews": reviews_data
        }

        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(
                    data,
                    file,
                    ensure_ascii=False,
                    indent=4
                )

        except OSError:
            show_message("Could not save your data.")

    # =================================================
    # MESSAGE
    # =================================================

    def show_message(message):

        snackbar = ft.SnackBar(
            content=ft.Text(message)
        )

        page.snack_bar = snackbar
        snackbar.open = True
        page.update()

     # =================================================
    # FAVORITES
    # =================================================

    def toggle_favorite(drama):

        if drama in favorites:
            favorites.remove(drama)
            message = "Removed from My List!"
        else:
            favorites.append(drama)
            message = "Added to My List!"

        save_data()
        show_message(message)
        refresh_current_screen()

    def refresh_current_screen():

        if current_section == "Home":
            home_screen()

        elif current_section == "Series":
            catalog_screen("Series")

        elif current_section == "Movies":
            catalog_screen("Movie")

        elif current_section == "My List":
            my_list_screen()


    # =================================================
    # HEADER
    # =================================================

    def header():

        return ft.Container(
            padding=ft.Padding(
                left=24,
                top=18,
                right=24,
                bottom=18
            ),
            bgcolor=DARK,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[

                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(
                                "MyDramaShelf",
                                size=27,
                                weight=ft.FontWeight.BOLD,
                                color=LAVENDER
                            ),

                            ft.Container(
                                width=58,
                                height=3,
                                bgcolor=LIGHT_BLUE,
                                border_radius=5
                            )
                        ]
                    ),

                    ft.Container(
                        padding=ft.Padding(
                            left=16,
                            top=10,
                            right=16,
                            bottom=10
                        ),
                        bgcolor=DARK_CARD,
                        border=ft.Border(
                            top=ft.BorderSide(width=1, color=PURPLE_DARK),
                            bottom=ft.BorderSide(width=1, color=PURPLE_DARK),
                            left=ft.BorderSide(width=1, color=PURPLE_DARK),
                            right=ft.BorderSide(width=1, color=PURPLE_DARK)
                        ),
                        border_radius=20,
                        content=ft.Row(
                            spacing=8,
                            controls=[
                                ft.Icon(
                                    ft.Icons.AUTO_AWESOME,
                                    color=ACCENT_PINK,
                                    size=16
                                ),

                                ft.Row(
                                   controls=[
                                      ft.Icon(
                                          ft.Icons.STAR,
                                          color="#16587B",
                                          size=16
                                ),
                                ft.Text(
                                    "Your personal drama collection",
                                    color=WHITE,
                                    size=13,
                                    weight=ft.FontWeight.W_500
                                )
                                    ],
                                    spacing=6
                                )
                            ]
                        )
                    )
                ]
            )
        )

     # =================================================
    # POSTER COMPLETO
    # =================================================

    def show_poster(drama):

        if not drama.get("image"):
            show_message("Poster not available yet.")
            return

        poster_dialog = ft.AlertDialog(
            modal=False,
            bgcolor="#F5EEDD",
            barrier_color="#000000CC",
            content=ft.Container(
                width=360,
                height=520,
                alignment=ft.Alignment.CENTER,
                content=ft.Image(
                    src=drama["image"],
                    width=330,
                    height=500,
                    fit=ft.BoxFit.CONTAIN
                )
            ),
            actions=[
                ft.TextButton(
                    "Close",
                    on_click=lambda e: page.pop_dialog()
                )
            ],
            actions_alignment=ft.MainAxisAlignment.CENTER
        )

        page.show_dialog(poster_dialog)


     # =================================================
    # DRAMA CARD
    # =================================================

    def drama_card(drama):

        is_favorite = drama in favorites

        poster = ft.Container(
            width=155,
            height=210,
            bgcolor=LIGHT_BLUE,
            border_radius=12,
            alignment=ft.Alignment.CENTER,

            content=(
                ft.Image(
                    src=drama["image"],
                    width=155,
                    height=210,
                    fit=ft.BoxFit.COVER,
                    border_radius=12
                )
                if drama.get("image")
                else ft.Text(
                    "Poster no disponible",
                    color=WHITE,
                    text_align=ft.TextAlign.CENTER
                )
            ),

            on_click=lambda e: show_poster(drama)
        )

        return ft.Container(
            width=175,
            padding=10,
            bgcolor=DARK_CARD,
            border_radius=15,

            content=ft.Column(
                spacing=8,
                controls=[

                    poster,

                    ft.Text(
                        drama["title"],
                        color=WHITE,
                        weight=ft.FontWeight.BOLD,
                        size=14,
                        max_lines=2
                    ),

                    ft.Text(
                        drama["country"],
                        color=GRAY,
                        size=12
                    ),

                    ft.Text(
                        f"⭐ {drama['rating']}"
                        if drama.get("rating")
                        else "⭐ Sin calificación",
                        color=WHITE,
                        size=12
                    ),

                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[

                            ft.IconButton(
                                icon=(
                                    ft.Icons.FAVORITE
                                    if is_favorite
                                    else ft.Icons.FAVORITE_BORDER
                                ),
                                icon_color=(
                                    "#E53935"
                                    if is_favorite
                                    else LAVENDER
                                ),
                                 tooltip=(
                                    "Remove from My List"
                                    if is_favorite
                                    else "Add to My List"
                                ),
                                on_click=lambda e, d=drama: toggle_favorite(d)
                            ),

                            ft.TextButton(
                                "View details",
                                on_click=lambda e, d=drama: show_details(d)
                            )
                        ]
                    )
                ]
            )
        )

    # =================================================
    # DRAMA SECTION
    # =================================================

    def drama_section(title, dramas):

        return ft.Column(
            spacing=15,
            controls=[

                ft.Text(
                    title,
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=WHITE
                ),

                ft.Row(
                    controls=[
                        drama_card(drama)
                        for drama in dramas
                    ],
                    scroll=ft.ScrollMode.AUTO,
                    spacing=15
                )
            ]
        )

    # =================================================
    # FEATURED BANNER
    # =================================================

    banner_task = None

    def featured_banner():

        nonlocal banner_task

        current_index = 0
        current_drama = DRAMAS[0]

        banner_label = ft.Text(
            "✦  FEATURED SERIES",
            color=LIGHT_BLUE,
            size=13,
            weight=ft.FontWeight.BOLD
        )

        banner_title = ft.Text(
            current_drama["title"],
            color=WHITE,
            size=32,
            weight=ft.FontWeight.BOLD
        )

        banner_info = ft.Text(
            "",
            color=LIGHT_BLUE,
            size=13
        )

        banner_rating = ft.Text(
            "",
            color="#FFD580",
            size=14,
            weight=ft.FontWeight.BOLD
        )

        banner_description = ft.Text(
            "",
            color=GRAY,
            size=13
        )

        banner_image = ft.Image(
            src=current_drama["image"],
            width=190,
            height=255,
            fit=ft.BoxFit.COVER,
            border_radius=16
        )

        image_frame = ft.Container(
            width=190,
            height=255,
            padding=4,
            bgcolor="#84B3CE",
            border_radius=20,
            offset=ft.Offset(0, 0),
            animate_offset=ft.Animation(
                450,
                ft.AnimationCurve.EASE_IN_OUT
            ),
            content=banner_image
        )

        indicator = ft.Text(
            "",
            color=WHITE,
            size=13,
            weight=ft.FontWeight.BOLD
        )

        explore_button = ft.FilledButton(
            "Explore now",
            on_click=lambda e: show_details(current_drama)
        )

        def refresh_information(drama):

            is_movie = drama.get("type") == "Movie"

            banner_label.value = (
                "✦  FEATURED MOVIE"
                if is_movie
                else "✦  FEATURED SERIES"
            )

            banner_title.value = drama["title"]

            banner_info.value = (
                f'{drama.get("country", "Unknown")}  •  '
                f'{drama.get("genre", "Drama")}'
            )

            banner_rating.value = (
                f'★  {drama.get("rating")}'
                if drama.get("rating")
                else "★  Not rated yet"
            )

            banner_description.value = (
                drama.get("description")
                or "Discover your next favorite story."
            )

            explore_button.on_click = (
                lambda e: show_details(drama)
            )

            indicator.value = "   ".join(
                "●" if i == current_index else "○"
                for i in range(len(DRAMAS))
            )

        async def update_banner(new_index):

            nonlocal current_index, current_drama

            if not DRAMAS:
                return

            new_index = new_index % len(DRAMAS)

            image_frame.offset = ft.Offset(-1.2, 0)
            image_frame.update()

            await asyncio.sleep(0.45)

            current_index = new_index
            current_drama = DRAMAS[current_index]

            # Cambiar imagen o mostrar fondo si no existe
            if current_drama.get("image"):

                 banner_image.src = current_drama["image"]
                 banner_image.visible = True

            else:

                banner_image.visible = False

            refresh_information(current_drama)

            banner_label.update()
            banner_title.update()
            banner_info.update()
            banner_rating.update()
            banner_description.update()
            explore_button.update()
            indicator.update()

            image_frame.offset = ft.Offset(1.2, 0)
            image_frame.update()

            await asyncio.sleep(0.05)

            image_frame.offset = ft.Offset(0, 0)
            image_frame.update()

        def next_banner(e):

            page.run_task(
                update_banner,
                current_index + 1
            )

        def previous_banner(e):

            page.run_task(
                update_banner,
                current_index - 1
            )

        previous_button = ft.IconButton(
            icon=ft.Icons.CHEVRON_LEFT,
            icon_color="#F5EEDD",
            bgcolor="#16587B",
            icon_size=20,
            on_click=previous_banner
        )

        next_button = ft.IconButton(
            icon=ft.Icons.CHEVRON_RIGHT,
            icon_color=WHITE,
            bgcolor="#42345F",
            icon_size=20,
            on_click=next_banner
        )


        refresh_information(current_drama)

        banner = ft.Container(
            height=310,
            padding=22,
            border_radius=24,

            gradient=ft.LinearGradient(
                begin=ft.Alignment.CENTER_LEFT,
                end=ft.Alignment.CENTER_RIGHT,
                colors=[
                    "#E8E1D5",
                    "#D6DFE0",
                    "#84B3CE"
                ]
            ),

            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[

                    ft.Column(
                        expand=True,
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=10,
                        controls=[
                            banner_label,
                            banner_title,
                            banner_info,
                            banner_rating,
                            banner_description,
                            explore_button,

                            ft.Row(
                                alignment=ft.MainAxisAlignment.START,
                                spacing=5,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    previous_button,
                                    indicator,
                                    next_button
                                ]
                            )
                        ]
                    ),

                    image_frame
                ]
            )
        )

        if banner_task is not None:
            banner_task.cancel()

        async def rotate_banner():

            while True:
                await asyncio.sleep(6)
                await update_banner(current_index + 1)

        banner_task = page.run_task(rotate_banner)

        return banner

    # =================================================
    # HOME SCREEN
    # =================================================

    def home_screen():

        page.controls.clear()

        content = ft.Column(
            spacing=25,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            controls=[

                featured_banner(),

                drama_section(
                    "Popular dramas",
                    DRAMAS
                ),

                drama_section(
                    "Thailand",
                    [
                        d for d in DRAMAS
                        if d["country"] == "Thailand"
                    ]
                ),

                drama_section(
                    "South Korea",
                    [
                        d for d in DRAMAS
                        if d["country"] == "South Korea"
                    ]
                ),

                drama_section(
                    "China",
                    [
                        d for d in DRAMAS
                        if d["country"] == "China"
                    ]
                )
            ]
        )

        show_screen(content, "Home")


      # =================================================
    # DETAILS SCREEN
    # =================================================

    def show_details(drama):

        watched_episodes = sorted(set(
            watched_data.get(drama["title"], [])
        ))

        episode_value = drama.get("episodes", 0)

        total_episodes = (
            episode_value
            if isinstance(episode_value, int) and episode_value > 0
            else 0
        )

        # IMPORTANTE: se crea antes de update_progress()
        episode_controls = []

        progress_text = ft.Text(
            f"{len(watched_episodes)} / {total_episodes} episodes watched",
            color="#16587B",
            size=13
        )

        progress_bar = ft.ProgressBar(
            value=(
                len(watched_episodes) / total_episodes
                if total_episodes > 0
                else 0
            ),
            color="#16587B",
            bgcolor="#84B3CE"
        )

        def update_progress():

            watched_episodes.sort()

            watched_data[drama["title"]] = watched_episodes

            progress_text.value = (
                f"{len(watched_episodes)} / "
                f"{total_episodes} episodes watched"
            )

            progress_bar.value = (
                len(watched_episodes) / total_episodes
                if total_episodes > 0
                else 0
            )

            save_data()

            page.update()

     # CREAR CHECKBOXES DE EPISODIOS

        if drama["type"] == "Series" and total_episodes > 0:

            for number in range(1, total_episodes + 1):

        
                def episode_changed(e, n=number):

                    if e.control.value:

                        if n not in watched_episodes:
                            watched_episodes.append(n)

                    else:

                        if n in watched_episodes:
                            watched_episodes.remove(n)

                    update_progress()

                checkbox = ft.Checkbox(
                    label=f"Episode {number}",
                    label_style=ft.TextStyle(color="#10445F"),
                    value=number in watched_episodes,
                    active_color="#10445F",
                    check_color="#FFFFFF",
                    on_change=episode_changed
                )

                episode_controls.append(checkbox)

        elif drama["type"] == "Series":

            episode_controls.append(
                ft.Text(
                    "Episode information is not available yet.",
                    color="#466F83"
                )
            )

        else:

            episode_controls.append(
                ft.Text(
                    "This is a movie. There are no episodes to track.",
                    color="#466F83"
                )
            )


         # REVIEW

        review_field = ft.TextField(
            label="Write your personal review",
            multiline=True,
            min_lines=4,
            max_lines=6,
            border_color="#16587B",
            focused_border_color="#84B3CE",
            color="#16587B",
            value=reviews_data.get(drama["title"], "")
        )

        review_status = ft.Text(
            "",
            color="#16587B",
            size=13
        )

        # REVIEW BUBBLE

        review_bubble_text = ft.Text(
            reviews_data.get(drama["title"], ""),
            color="#16587B",
            size=16
        )

        review_bubble = ft.Container(
            expand=3,
            visible=bool(reviews_data.get(drama["title"], "").strip()),
            padding=25,
            bgcolor="#F5EEDD",
            border=ft.Border(
                top=ft.BorderSide(2, "#16587B"),
                bottom=ft.BorderSide(2, "#16587B"),
                left=ft.BorderSide(2, "#16587B"),
                right=ft.BorderSide(2, "#16587B")
            ),
            border_radius=25,
            content=ft.Column(
                spacing=15,
                controls=[
                    ft.Text(
                        "MY REVIEW",
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color="#16587B"
                    ),
                    review_bubble_text
                ]
            )
        )


        def save_review(e):
            review = (review_field.value or "").strip()

            if review:
                reviews_data[drama["title"]] = review
                review_bubble_text.value = review
                review_bubble.visible = True

                save_data()

                review_status.value = (
                    "✓ Your review has been saved successfully!"
                )
                review_status.color = "#16587B"

            else:
                review_status.value = (
                    "Please write a review before saving."
                )
                review_status.color = "#B54747"

            page.update()


        # POSTER DE DETALLES

        if drama.get("image"):

            detail_poster = ft.Image(
                src=drama["image"],
                width=190,
                height=280,
                fit=ft.BoxFit.COVER,
                border_radius=14
            )

        else:

            detail_poster = ft.Container(
                width=190,
                height=280,
                bgcolor="#D6DFE0",
                border_radius=14,
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    "Poster no disponible",
                    color="#16587B",
                    text_align=ft.TextAlign.CENTER
                )
            )


        # CONTENIDO DE DETALLES

        details_content = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[

                ft.TextButton(
                    "← Back",
                    on_click=lambda e: go_back()
                ),

                # INFORMACIÓN PRINCIPAL

                ft.Container(
                    padding=20,
                    bgcolor="#84B3CE",
                    border_radius=20,

                    content=ft.Row(
                        spacing=20,
                        vertical_alignment=ft.CrossAxisAlignment.START,
                        controls=[

                            detail_poster,

                            ft.Column(
                                expand=True,
                                spacing=12,
                                controls=[

                                    ft.Text(
                                        "FEATURED MOVIE"
                                        if drama["type"] == "Movie"
                                        else "DRAMA DETAILS",
                                        size=11,
                                        weight=ft.FontWeight.BOLD,
                                        color="#16587B"
                                    ),

                                     ft.Text(
                                        drama["title"],
                                        size=27,
                                        weight=ft.FontWeight.BOLD,
                                        color="#16587B"
                                    ),

                                    ft.Text(
                                        drama["country"],
                                        size=15,
                                        color="#466F83"
                                    ),

                                    ft.Text(
                                        drama["genre"],
                                        size=13,
                                        color="#466F83"
                                    ),

                                    ft.Row(
                                        spacing=6,
                                        controls=[

                                            ft.Icon(
                                                ft.Icons.STAR,
                                                color="#16587B",
                                                size=19
                                            ),

                                            ft.Text(
                                                str(drama["rating"])
                                                if drama.get("rating")
                                                else "Not rated yet",
                                                color="#16587B",
                                                size=16,
                                                weight=ft.FontWeight.BOLD
                                            )
                                        ]
                                    ),

                                    ft.Text(
                                        f"{total_episodes} episodes"
                                        if drama["type"] == "Series"
                                        else "Movie",
                                        color="#16587B",
                                        size=13
                                    ),

                                    ft.Text(
                                        f"Release: {drama.get('release_day') or 'Not available'}",
                                        color="#16587B",
                                        size=12
                                    ),

                                    ft.FilledButton(
                                        "♥  Add to My List"
                                        if drama not in favorites
                                        else "♥  Remove from My List",
                                        on_click=lambda e: toggle_favorite(drama)
                                    )
                                ]
                            )
                        ]
                    )
                ),

                # DESCRIPTION

                ft.Container(
                    padding=18,
                    bgcolor="#F5EEDD",
                    border_radius=16,

                    content=ft.Column(
                        spacing=10,
                        controls=[

                            ft.Text(
                                "About this drama",
                                size=21,
                                weight=ft.FontWeight.BOLD,
                                color="#16587B"
                            ),

                            ft.Text(
                                drama.get("description")
                                or "No description available yet.",
                                color="#466F83",
                                size=14
                            )
                        ]
                    )
                ),

                 # EPISODE PROGRESS

                ft.Container(
                    padding=18,
                    bgcolor="#F5EEDD",
                    border_radius=16,

                    content=ft.Column(
                        spacing=12,
                        controls=[

                            ft.Text(
                                "My episode progress",
                                size=21,
                                weight=ft.FontWeight.BOLD,
                                color="#16587B"
                            ),

                            progress_text,

                            progress_bar,

                            ft.Column(
                                spacing=5,
                                controls=episode_controls
                            )
                        ]
                    )
                ),

                # PERSONAL REVIEW

                ft.Row(
                    spacing=20,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        # REVIEW FORM
                        ft.Container(
                            expand=2,
                            padding=18,
                            bgcolor="#F5EEDD",
                            border_radius=16,
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text(
                                        "My personal review",
                                        size=21,
                                        weight=ft.FontWeight.BOLD,
                                        color="#16587B"
                                    ),
                                    review_field,
                                    ft.FilledButton(
                                        "Save review",
                                        icon=ft.Icons.SAVE,
                                        on_click=save_review
                                    ),
                                    review_status
                                ]
                            )
                        ),

                        # REVIEW BUBBLE
                        review_bubble
                    ]
                )
            ]
        )

        show_screen(details_content, current_section)


   # =================================================
    # NAVIGATION
    # =================================================

    def go_back():

        if current_section == "Series":
            catalog_screen("Series")

        elif current_section == "Movies":
            catalog_screen("Movie")

        elif current_section == "My List":
            my_list_screen()

        else:
            home_screen()

    def show_screen(content, section):

        nonlocal current_section

        current_section = section

        page.controls.clear()

        navigation = ft.Container(
            width=190,
            bgcolor=DARK_CARD,
            padding=15,

            content=ft.Column(
                spacing=12,
                controls=[

                    ft.Text(
                        "MyDramaShelf",
                        color=LAVENDER,
                        size=20,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Divider(color=PURPLE_DARK),

                    ft.TextButton(
                        "⌂  Home",
                        style=ft.ButtonStyle(color="#16587B"),
                        on_click=lambda e: home_screen()
                    ),

                    ft.TextButton(
                        "▣  Series",
                        style=ft.ButtonStyle(color="#16587B"),
                        on_click=lambda e: catalog_screen("Series")
                    ),

                    ft.TextButton(
                        "▣  Movies",
                        style=ft.ButtonStyle(color="#16587B"),
                        on_click=lambda e: catalog_screen("Movie")
                    ),

                    ft.TextButton(
                        "♡  My List",
                        style=ft.ButtonStyle(color="#16587B"),
                        on_click=lambda e: my_list_screen()
                    )
                ]
            )
        )

        page.add(
            ft.Row(
                expand=True,
                spacing=0,
                controls=[

                    navigation,

                    ft.VerticalDivider(
                        width=1,
                        color=PURPLE_DARK
                    ),

                    ft.Column(
                        expand=True,
                        spacing=0,
                        controls=[

                            header(),

                            ft.Container(
                                padding=25,
                                expand=True,
                                content=content
                            )
                        ]
                    )
                ]
            )
        )

        page.update()


    # =================================================
    # CATALOG
    # =================================================

    def catalog_screen(category):

        dramas = [
            drama for drama in DRAMAS
            if drama["type"] == category
        ]

        title = (
            "Series"
            if category == "Series"
            else "Movies"
        )

        content = ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=20,
            controls=[

                ft.Text(
                    title,
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=WHITE
                ),

                ft.Row(
                    wrap=True,
                    spacing=15,
                    run_spacing=15,
                    controls=[
                        drama_card(drama)
                        for drama in dramas
                    ]
                )
            ]
        )

        show_screen(content, title)

    # =================================================
    # MY LIST
    # =================================================

    def my_list_screen():

        if favorites:

            series_favorites = [
                drama for drama in favorites
                if drama.get("type") != "Movie"
            ]

            movie_favorites = [
                drama for drama in favorites
                if drama.get("type") == "Movie"
            ]

            controls = [

                ft.Text(
                    "My List",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                    color="#16587B"
                ),

                ft.Text(
                    "Your personal collection of favorites.",
                    size=14,
                    color="#466F83"
                ),

                ft.Container(
                    padding=15,
                    bgcolor="#84B3CE",
                    border_radius=15,

                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[

                            ft.Column(
                                spacing=3,
                                controls=[

                                    ft.Text(
                                        "SAVED TITLES",
                                        size=11,
                                        color="#16587B",
                                        weight=ft.FontWeight.BOLD
                                    ),

                                    ft.Text(
                                        str(len(favorites)),
                                        size=25,
                                        color="#16587B",
                                        weight=ft.FontWeight.BOLD
                                    )
                                ]
                            ),

                             ft.Icon(
                                ft.Icons.FAVORITE,
                                size=35,
                                color="#16587B"
                            )
                        ]
                    )
                )
            ]

            # SERIES FAVORITAS

            if series_favorites:

                controls.extend([

                    ft.Text(
                        "My Series",
                        size=21,
                        weight=ft.FontWeight.BOLD,
                        color="#16587B"
                    ),

                    ft.Row(
                        wrap=True,
                        spacing=15,
                        run_spacing=15,

                        controls=[

                            ft.Column(
                                spacing=6,
                                controls=[

                                    drama_card(drama),

                                    ft.OutlinedButton(
                                        "Remove from My List",
                                        on_click=lambda e, d=drama: toggle_favorite(d)
                                    )
                                ]
                            )

                            for drama in series_favorites
                        ]
                    )
                ])

            # PELÍCULAS FAVORITAS

            if movie_favorites:

                controls.extend([

                    ft.Text(
                        "My Movies",
                        size=21,
                        weight=ft.FontWeight.BOLD,
                        color="#16587B"
                    ),

                    ft.Row(
                        wrap=True,
                        spacing=15,
                        run_spacing=15,

                        controls=[

                            ft.Column(
                                spacing=6,
                                controls=[

                                    drama_card(drama),

                                    ft.OutlinedButton(
                                        "Remove from My List",
                                        on_click=lambda e, d=drama: toggle_favorite(d)
                                    )
                                ]
                            )

                            for drama in movie_favorites
                        ]
                    )
                ])

            content = ft.Column(
                expand=True,
                scroll=ft.ScrollMode.AUTO,
                spacing=18,
                controls=controls
            )

        else:

            content = ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                expand=True,
                spacing=12,

                controls=[

                    ft.Icon(
                        ft.Icons.FAVORITE_BORDER,
                        size=65,
                        color="#16587B"
                    ),

                    ft.Text(
                        "Your list is empty",
                        size=23,
                        weight=ft.FontWeight.BOLD,
                        color="#16587B"
                    ),

                    ft.Text(
                        "Add dramas and movies to your list\n"
                        "and they will appear here.",
                        color="#466F83",
                        text_align=ft.TextAlign.CENTER
                    )
                ]
            )

        show_screen(content, "My List")

    # =================================================
    # START APP
    # =================================================

    home_screen()


ft.run(main)