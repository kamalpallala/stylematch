from urllib.parse import quote_plus


def create_links(product_name):
    """
    Creates shopping search links for
    Flipkart, Amazon and Myntra.
    """

    search = quote_plus(product_name + " for men")

    return {
        "flipkart": f"https://www.flipkart.com/search?q={search}",
        "amazon": f"https://www.amazon.in/s?k={search}",
        "myntra": f"https://www.myntra.com/{quote_plus(product_name.lower())}"
    }


def get_recommendation(color):

    outfits = {

        "Blue": {

            "pants": [
                "Beige Chinos",
                "White Chinos",
                "Grey Slim Fit Jeans"
            ],

            "shoes": [
                "White Sneakers",
                "Brown Loafers",
                "Black Sneakers"
            ],

            "belts": [
                "Brown Leather Belt",
                "Black Leather Belt"
            ],

            "watches": [
                "Titan Silver Watch",
                "Fossil Black Watch"
            ]

        },

        "Black": {

            "pants": [
                "Grey Jeans",
                "White Chinos",
                "Beige Chinos"
            ],

            "shoes": [
                "White Sneakers",
                "Brown Leather Shoes",
                "Black Boots"
            ],

            "belts": [
                "Black Leather Belt",
                "Brown Leather Belt"
            ],

            "watches": [
                "Casio Black Watch",
                "Titan Silver Watch"
            ]

        },

        "White": {

            "pants": [
                "Blue Jeans",
                "Black Chinos",
                "Grey Trousers"
            ],

            "shoes": [
                "Brown Loafers",
                "White Sneakers",
                "Black Sneakers"
            ],

            "belts": [
                "Brown Leather Belt",
                "Black Leather Belt"
            ],

            "watches": [
                "Titan Silver Watch",
                "Fossil Brown Watch"
            ]

        },

        "Grey": {

            "pants": [
                "Black Jeans",
                "Blue Jeans",
                "White Chinos"
            ],

            "shoes": [
                "White Sneakers",
                "Black Sneakers",
                "Brown Loafers"
            ],

            "belts": [
                "Black Leather Belt",
                "Brown Leather Belt"
            ],

            "watches": [
                "Titan Silver Watch",
                "Casio Black Watch"
            ]

        },

        "Green": {

            "pants": [
                "Beige Chinos",
                "Black Jeans",
                "White Chinos"
            ],

            "shoes": [
                "White Sneakers",
                "Brown Boots",
                "Brown Loafers"
            ],

            "belts": [
                "Brown Leather Belt",
                "Black Leather Belt"
            ],

            "watches": [
                "Titan Brown Watch",
                "Fossil Black Watch"
            ]

        },

        "Red": {

            "pants": [
                "Black Jeans",
                "Blue Jeans",
                "Grey Chinos"
            ],

            "shoes": [
                "White Sneakers",
                "Black Sneakers",
                "Brown Loafers"
            ],

            "belts": [
                "Black Leather Belt",
                "Brown Leather Belt"
            ],

            "watches": [
                "Titan Black Watch",
                "Casio Silver Watch"
            ]

        }

    }

    if color not in outfits:
        color = "Blue"

    result = outfits[color]

    for category in result:

        items = []

        for product in result[category]:

            items.append({

                "name": product,

                "links": create_links(product)

            })

        result[category] = items

    return result