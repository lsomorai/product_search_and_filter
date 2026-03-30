from django.core.management.base import BaseCommand
from products.models import Category, Tag, Product


CATEGORIES = ["Electronics", "Clothing", "Home & Kitchen", "Books", "Sports"]

TAGS = [
    "New Arrival", "Best Seller", "On Sale", "Premium", "Eco-Friendly",
    "Limited Edition", "Trending", "Budget", "Gift Idea", "Seasonal",
]

PRODUCTS = [
    {
        "name": "Wireless Noise-Cancelling Headphones",
        "description": "Premium over-ear headphones with active noise cancellation, 30-hour battery life, and rich bass. Perfect for commuting, working, or relaxing.",
        "price": "249.99",
        "category": "Electronics",
        "tags": ["Best Seller", "Premium"],
    },
    {
        "name": "Organic Cotton T-Shirt",
        "description": "Soft and breathable crew-neck tee made from 100% organic cotton. Available in multiple earth-tone colors.",
        "price": "29.99",
        "category": "Clothing",
        "tags": ["Eco-Friendly", "New Arrival"],
    },
    {
        "name": "Cast Iron Skillet 12-Inch",
        "description": "Pre-seasoned cast iron skillet that provides even heat distribution. Ideal for searing, baking, and frying. Built to last a lifetime.",
        "price": "44.95",
        "category": "Home & Kitchen",
        "tags": ["Best Seller", "Premium"],
    },
    {
        "name": "Python Crash Course",
        "description": "A hands-on, project-based introduction to programming. Covers fundamentals, data visualization, web apps, and more.",
        "price": "35.00",
        "category": "Books",
        "tags": ["Best Seller", "Gift Idea"],
    },
    {
        "name": "Yoga Mat with Alignment Lines",
        "description": "Non-slip TPE yoga mat with body alignment guides. Extra thick cushioning for joint support during workouts.",
        "price": "38.50",
        "category": "Sports",
        "tags": ["Eco-Friendly", "Trending"],
    },
    {
        "name": "Bluetooth Portable Speaker",
        "description": "Compact waterproof speaker with 360-degree sound. 12-hour playtime and built-in microphone for hands-free calls.",
        "price": "79.99",
        "category": "Electronics",
        "tags": ["On Sale", "Trending"],
    },
    {
        "name": "Merino Wool Sweater",
        "description": "Lightweight yet warm merino wool pullover. Naturally temperature-regulating and odor-resistant for all-day comfort.",
        "price": "89.00",
        "category": "Clothing",
        "tags": ["Premium", "Seasonal"],
    },
    {
        "name": "Stainless Steel Water Bottle",
        "description": "Double-wall vacuum insulated bottle keeps drinks cold for 24 hours or hot for 12. BPA-free and leak-proof.",
        "price": "24.99",
        "category": "Home & Kitchen",
        "tags": ["Eco-Friendly", "Budget"],
    },
    {
        "name": "The Design of Everyday Things",
        "description": "A classic exploration of human-centered design by Don Norman. Essential reading for designers, engineers, and product managers.",
        "price": "18.99",
        "category": "Books",
        "tags": ["Gift Idea", "Best Seller"],
    },
    {
        "name": "Resistance Bands Set",
        "description": "Set of 5 latex-free resistance bands with varying tension levels. Includes carrying bag and exercise guide.",
        "price": "19.99",
        "category": "Sports",
        "tags": ["Budget", "New Arrival"],
    },
    {
        "name": "Mechanical Keyboard RGB",
        "description": "Compact 75% layout mechanical keyboard with hot-swappable switches, per-key RGB lighting, and USB-C connectivity.",
        "price": "129.00",
        "category": "Electronics",
        "tags": ["New Arrival", "Trending"],
    },
    {
        "name": "Linen Blend Trousers",
        "description": "Relaxed-fit trousers in a breathable linen-cotton blend. Elastic waistband with drawstring for an adjustable fit.",
        "price": "55.00",
        "category": "Clothing",
        "tags": ["Seasonal", "New Arrival"],
    },
    {
        "name": "Ceramic Pour-Over Coffee Dripper",
        "description": "Handcrafted ceramic coffee dripper for a clean, flavorful cup. Works with standard #2 filters.",
        "price": "32.00",
        "category": "Home & Kitchen",
        "tags": ["Premium", "Gift Idea"],
    },
    {
        "name": "Atomic Habits",
        "description": "James Clear's guide to building good habits and breaking bad ones. Practical strategies backed by scientific research.",
        "price": "16.99",
        "category": "Books",
        "tags": ["Best Seller", "Trending"],
    },
    {
        "name": "Running Shoes Ultralight",
        "description": "Lightweight neutral running shoes with responsive foam cushioning and breathable mesh upper. Ideal for daily training.",
        "price": "119.95",
        "category": "Sports",
        "tags": ["Premium", "New Arrival"],
    },
    {
        "name": "USB-C Hub 7-in-1",
        "description": "Multiport adapter with HDMI 4K, USB 3.0, SD card reader, and 100W power delivery pass-through.",
        "price": "49.99",
        "category": "Electronics",
        "tags": ["Budget", "Best Seller"],
    },
    {
        "name": "Recycled Polyester Jacket",
        "description": "Water-resistant windbreaker made from recycled ocean plastic. Packable design folds into its own pocket.",
        "price": "95.00",
        "category": "Clothing",
        "tags": ["Eco-Friendly", "Limited Edition"],
    },
    {
        "name": "Bamboo Cutting Board Set",
        "description": "Set of 3 organic bamboo cutting boards in graduated sizes. Knife-friendly surface with juice grooves.",
        "price": "28.00",
        "category": "Home & Kitchen",
        "tags": ["Eco-Friendly", "Budget"],
    },
    {
        "name": "Dune by Frank Herbert",
        "description": "The epic science fiction masterpiece about politics, religion, and ecology on the desert planet Arrakis.",
        "price": "12.99",
        "category": "Books",
        "tags": ["Gift Idea", "On Sale"],
    },
    {
        "name": "Adjustable Dumbbell Set",
        "description": "Space-saving adjustable dumbbells ranging from 5 to 52.5 lbs. Quick-change weight selector dial for seamless transitions.",
        "price": "299.00",
        "category": "Sports",
        "tags": ["Premium", "Limited Edition"],
    },
]


class Command(BaseCommand):
    help = "Seed the database with sample products, categories, and tags"

    def handle(self, *args, **options):
        categories = {}
        for name in CATEGORIES:
            obj, created = Category.objects.get_or_create(name=name)
            categories[name] = obj
            if created:
                self.stdout.write(f"  Created category: {name}")

        tags = {}
        for name in TAGS:
            obj, created = Tag.objects.get_or_create(name=name)
            tags[name] = obj
            if created:
                self.stdout.write(f"  Created tag: {name}")

        created_count = 0
        for data in PRODUCTS:
            product, created = Product.objects.get_or_create(
                name=data["name"],
                defaults={
                    "description": data["description"],
                    "price": data["price"],
                    "category": categories[data["category"]],
                },
            )
            if created:
                product.tags.set([tags[t] for t in data["tags"]])
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Done! {created_count} products created "
                f"({len(PRODUCTS) - created_count} already existed)."
            )
        )
