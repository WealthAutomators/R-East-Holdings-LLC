#!/usr/bin/env python3
"""Copy matched library images and emit data/products.ts for R East Holdings LLC."""
from __future__ import annotations

import os
import shutil
from pathlib import Path

LIBRARY = Path.home() / "Documents/Ecommerce-Product-Library"
PROJECT = Path("/Users/solomon/Documents/LLC Websites/R East Holdings LLC")
DEST = PROJECT / "public/products"

# Each product: library-relative image paths (1 or 2), copied to /products/{slug}-N.jpg
CATALOG = [
    # --- Reused (~20%) ---
    {
        "id": "p1",
        "slug": "electric-kettle",
        "name": "Electric Glass Kettle",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "reused": True,
        "images": ["images/kitchen-dining/tea-kettle-001.jpg"],
        "imageAlt": "Glass and metal stovetop-style kettle on a warm kitchen surface",
        "description": "A 1.7-liter borosilicate glass kettle with a calm LED boil indicator, auto shut-off, and boil-dry protection for unhurried mornings.",
        "features": ["1.7L capacity", "LED boil indicator", "Auto shut-off", "360° swivel base"],
        "specifications": {"Capacity": "1.7L", "Power": "1500W", "Material": "Borosilicate glass", "Color": "Clear / graphite"},
        "price": 44.99,
        "salePrice": 36.99,
        "rating": 4.7,
        "reviews": 267,
        "stock": 70,
        "badge": "Sale",
        "featured": True,
        "bestseller": True,
        "sku": "REH-KD-001",
    },
    {
        "id": "p2",
        "slug": "coffee-grinder",
        "name": "Burr Coffee Grinder",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "reused": True,
        "images": ["images/kitchen-dining/coffee-grinder-001.jpg"],
        "imageAlt": "Manual burr coffee grinder with a wooden body and metal hopper",
        "description": "A conical burr grinder with eighteen settings from espresso to French press, made for a consistent cup without occupying the whole counter.",
        "features": ["18 grind settings", "Conical burr design", "One-touch operation", "Removable hopper"],
        "specifications": {"Settings": "18 levels", "Capacity": "8 oz beans", "Power": "110W", "Color": "Black / wood"},
        "price": 54.99,
        "rating": 4.6,
        "reviews": 189,
        "stock": 55,
        "featured": True,
        "sku": "REH-KD-002",
    },
    {
        "id": "p3",
        "slug": "bath-towel-set",
        "name": "Luxury Bath Towel Set",
        "category": "Personal",
        "categorySlug": "personal",
        "reused": True,
        "images": ["images/gifts-lifestyle/bath-towel-set-001.jpg"],
        "imageAlt": "Stacked ivory and taupe bath towels in a quiet linen setting",
        "description": "A six-piece cotton towel set in soft neutrals — two bath towels, two hand towels, and two washcloths with a dense, quick-drying weave.",
        "features": ["600 GSM cotton", "Six-piece set", "Quick-drying weave", "Machine washable"],
        "specifications": {"Material": "100% cotton", "Weight": "600 GSM", "Pieces": "6", "Color": "Warm stone"},
        "price": 59.99,
        "salePrice": 47.99,
        "rating": 4.7,
        "reviews": 298,
        "stock": 90,
        "badge": "Sale",
        "featured": True,
        "bestseller": True,
        "sku": "REH-PR-001",
    },
    {
        "id": "p4",
        "slug": "yoga-mat",
        "name": "Premium Non-Slip Yoga Mat",
        "category": "Fitness & Wellness",
        "categorySlug": "fitness-wellness",
        "reused": True,
        "images": ["images/fitness-wellness/yoga-mat-001.jpg", "images/fitness-wellness/yoga-mat-002.jpg"],
        "imageAlt": "Rolled non-slip yoga mat in a muted earth tone",
        "description": "An extra-thick 6mm mat with quiet grip and alignment marks for yoga, stretching, and unhurried floor work at home.",
        "features": ["6mm cushioning", "Alignment guides", "Non-slip texture", "Carrying strap included"],
        "specifications": {"Thickness": "6mm", "Dimensions": "72×24 in", "Material": "TPE", "Color": "Warm clay"},
        "price": 34.99,
        "rating": 4.7,
        "reviews": 389,
        "stock": 100,
        "featured": True,
        "bestseller": True,
        "sku": "REH-FW-001",
    },
    {
        "id": "p5",
        "slug": "standing-desk-lamp",
        "name": "LED Standing Desk Lamp",
        "category": "Lighting",
        "categorySlug": "lighting",
        "reused": True,
        "images": ["images/electronics/clip-desk-light-001.jpg"],
        "imageAlt": "Adjustable LED clip desk lamp in matte black",
        "description": "A compact LED task lamp with five brightness levels, three color temperatures, and a USB port for evening desk work.",
        "features": ["5 brightness levels", "3 color temperatures", "USB charging port", "Flexible arm"],
        "specifications": {"Power": "10W LED", "Color Temp": "3000K–6500K", "USB Port": "5V/1A", "Color": "Graphite"},
        "price": 39.99,
        "rating": 4.6,
        "reviews": 178,
        "stock": 85,
        "featured": True,
        "sku": "REH-LT-001",
    },
    {
        "id": "p6",
        "slug": "leather-wallet",
        "name": "Slim Leather Wallet",
        "category": "Accessories",
        "categorySlug": "accessories",
        "reused": True,
        "images": ["images/accessories/leather-wallet-001.jpg", "images/accessories/leather-wallet-002.jpg"],
        "imageAlt": "Slim brown leather bifold wallet on a dark surface",
        "description": "A slim genuine-leather bifold with RFID blocking, eight card slots, and a profile that sits comfortably in a jacket or pocket.",
        "features": ["Genuine leather", "RFID blocking", "8 card slots", "Slim profile"],
        "specifications": {"Material": "Genuine leather", "Slots": "8 card + 1 bill", "RFID": "Yes", "Color": "Warm brown"},
        "price": 29.99,
        "rating": 4.5,
        "reviews": 156,
        "stock": 120,
        "sku": "REH-AC-001",
    },
    {
        "id": "p7",
        "slug": "sunglasses-classic",
        "name": "Classic Polarized Sunglasses",
        "category": "Accessories",
        "categorySlug": "accessories",
        "reused": True,
        "images": ["images/accessories/sunglasses-001.jpg", "images/accessories/sunglasses-002.jpg"],
        "imageAlt": "Classic polarized sunglasses with a refined metal frame",
        "description": "Timeless sunglasses with polarized lenses, UV400 protection, and a lightweight metal frame for bright weekend days.",
        "features": ["Polarized lenses", "UV400 protection", "Lightweight metal frame", "Hard case included"],
        "specifications": {"Lens": "Polarized", "Protection": "UV400", "Frame": "Metal", "Color": "Gold / green"},
        "price": 24.99,
        "salePrice": 19.99,
        "rating": 4.3,
        "reviews": 89,
        "stock": 200,
        "badge": "Sale",
        "sku": "REH-AC-002",
    },
    {
        "id": "p8",
        "slug": "essential-oil-diffuser",
        "name": "Ultrasonic Essential Oil Diffuser",
        "category": "Personal",
        "categorySlug": "personal",
        "reused": True,
        "keep_existing": ["essential-oil-diffuser-1.jpg", "essential-oil-diffuser-2.jpg"],
        "imageAlt": "Wood-grain ultrasonic essential oil diffuser with a soft mist",
        "description": "A 300ml ultrasonic diffuser with seven quiet LED modes and auto shut-off for evening rooms and bedside tables.",
        "features": ["300ml capacity", "7 LED color modes", "Auto shut-off", "Whisper-quiet operation"],
        "specifications": {"Capacity": "300ml", "Runtime": "Up to 10 hrs", "Material": "BPA-free PP", "Color": "Warm wood grain"},
        "price": 27.99,
        "rating": 4.5,
        "reviews": 176,
        "stock": 70,
        "sku": "REH-PR-002",
    },
    {
        "id": "p9",
        "slug": "foam-roller",
        "name": "High-Density Foam Roller",
        "category": "Fitness & Wellness",
        "categorySlug": "fitness-wellness",
        "reused": True,
        "images": ["images/fitness-wellness/foam-roller-001.jpg"],
        "imageAlt": "High-density foam roller for mobility work",
        "description": "A firm foam roller for recovery, mobility, and after-walk stretching, with a simple exercise guide included.",
        "features": ["High-density EVA foam", "Deep tissue massage", "Exercise guide included", "Durable construction"],
        "specifications": {"Length": "18 in", "Diameter": "6 in", "Material": "EVA foam", "Color": "Charcoal"},
        "price": 22.99,
        "rating": 4.6,
        "reviews": 203,
        "stock": 95,
        "newArrival": True,
        "sku": "REH-FW-002",
    },
    {
        "id": "p10",
        "slug": "vitamin-c-serum-set",
        "name": "Vitamin C Skincare Set",
        "category": "Personal",
        "categorySlug": "personal",
        "reused": True,
        "keep_existing": ["vitamin-c-serum-set-1.jpg", "vitamin-c-serum-set-2.jpg"],
        "imageAlt": "Vitamin C serum bottles arranged with a moisturizer and cleanser",
        "description": "A three-piece brightening set with vitamin C serum, a hydrating moisturizer, and a gentle daily cleanser for an unfussy routine.",
        "features": ["Vitamin C brightening serum", "Hydrating moisturizer", "Gentle daily cleanser", "Dermatologist tested"],
        "specifications": {"Set Includes": "3 products", "Skin Type": "All types", "Volume": "Serum 1oz + cream 1.7oz", "Cruelty Free": "Yes"},
        "price": 42.99,
        "rating": 4.6,
        "reviews": 213,
        "stock": 80,
        "newArrival": True,
        "sku": "REH-PR-003",
    },
    # --- New home ---
    {
        "id": "p11",
        "slug": "meadow-linen-duvet",
        "name": "Meadow Linen Duvet Set",
        "category": "Home",
        "categorySlug": "home-living",
        "images": ["images/home-living/linen-bedding-set-001.jpg"],
        "imageAlt": "Stone-washed linen duvet and pillowcases in a sunlit bedroom",
        "description": "Stone-washed European linen in a warm parchment tone that softens with every sleep. Duvet cover and two pillowcases, made for year-round layering.",
        "features": ["Stone-washed linen", "Queen set with two shams", "Breathable year-round weight", "Hidden buttons"],
        "specifications": {"Material": "100% linen", "Size": "Queen", "Includes": "Duvet cover + 2 shams", "Color": "Parchment"},
        "price": 198.00,
        "rating": 4.8,
        "reviews": 142,
        "stock": 34,
        "featured": True,
        "bestseller": True,
        "sku": "REH-HM-001",
    },
    {
        "id": "p12",
        "slug": "riverstone-knit-throw",
        "name": "Riverstone Knit Throw",
        "category": "Home",
        "categorySlug": "home-living",
        "images": ["images/home-living/knit-throw-blanket-001.jpg"],
        "imageAlt": "Chunky knit throw blanket folded on a sofa in warm ivory",
        "description": "A substantial cotton knit throw for the end of a sofa or the foot of a bed — heavy enough to feel considered, light enough for spring evenings.",
        "features": ["Cotton knit", "50×60 in", "Tassel edge", "Machine wash cold"],
        "specifications": {"Material": "100% cotton", "Size": "50×60 in", "Weight": "2.4 lb", "Color": "Ivory stone"},
        "price": 78.00,
        "rating": 4.7,
        "reviews": 211,
        "stock": 62,
        "bestseller": True,
        "sku": "REH-HM-002",
    },
    {
        "id": "p13",
        "slug": "parchment-linen-cushions",
        "name": "Parchment Linen Cushions",
        "category": "Home",
        "categorySlug": "home-living",
        "images": ["images/home-living/linen-cushion-cover-001.jpg", "images/home-living/linen-cushion-cover-002.jpg"],
        "imageAlt": "Pair of linen cushion covers in a soft oatmeal weave",
        "description": "A pair of linen cushion covers with a quiet oatmeal weave and hidden zippers — the sort of detail that settles a room without announcing itself.",
        "features": ["Set of two covers", "Hidden zipper", "Knife-edge finish", "Inserts sold separately"],
        "specifications": {"Material": "Linen blend", "Size": "20×20 in", "Quantity": "2 covers", "Color": "Oatmeal"},
        "price": 48.00,
        "rating": 4.6,
        "reviews": 96,
        "stock": 80,
        "sku": "REH-HM-003",
    },
    {
        "id": "p14",
        "slug": "harewood-ceramic-vase",
        "name": "Harewood Ceramic Vase",
        "category": "Home",
        "categorySlug": "home-living",
        "images": ["images/home-living/ceramic-vase-001.jpg", "images/home-living/ceramic-vase-002.jpg"],
        "imageAlt": "Hand-glazed ceramic vase in a muted clay tone",
        "description": "A hand-glazed vessel with a slightly irregular rim, sized for branches, garden cuttings, or a single stem on a dining table.",
        "features": ["Hand-glazed stoneware", "Water-tight interior", "10 in height", "Unglazed foot"],
        "specifications": {"Material": "Stoneware", "Height": "10 in", "Opening": "3.5 in", "Color": "Clay"},
        "price": 64.00,
        "rating": 4.8,
        "reviews": 74,
        "stock": 41,
        "featured": True,
        "sku": "REH-HM-004",
    },
    {
        "id": "p15",
        "slug": "doylestown-round-mirror",
        "name": "Doylestown Round Mirror",
        "category": "Home",
        "categorySlug": "home-living",
        "images": ["images/home-living/round-wall-mirror-001.jpg"],
        "imageAlt": "Round wall mirror with a slim warm-metal frame",
        "description": "A 28-inch round mirror in a slim warm-metal frame — useful in an entry, above a dresser, or opposite a window for borrowed light.",
        "features": ["28 in diameter", "Warm metal frame", "Beveled glass", "Keyhole hanging"],
        "specifications": {"Diameter": "28 in", "Frame": "Brass-tone metal", "Glass": "Beveled", "Color": "Warm brass"},
        "price": 168.00,
        "rating": 4.7,
        "reviews": 58,
        "stock": 27,
        "sku": "REH-HM-005",
    },
    {
        "id": "p16",
        "slug": "fieldcrest-armchair",
        "name": "Studio Ceramic Planter",
        "category": "Home",
        "categorySlug": "home-living",
        "images": ["images/home-living/accent-armchair-001.jpg"],
        "imageAlt": "Upholstered accent armchair in a warm oatmeal fabric",
        "description": "A compact armchair with a deep seat and oatmeal upholstery, scaled for a reading corner or the end of a bed rather than a formal parlor.",
        "features": ["Performance weave", "Kiln-dried frame", "Removable cushion", "Solid wood legs"],
        "specifications": {"Width": "31 in", "Upholstery": "Oatmeal weave", "Frame": "Kiln-dried hardwood", "Color": "Warm stone"},
        "price": 795.00,
        "rating": 4.9,
        "reviews": 41,
        "stock": 12,
        "featured": True,
        "sku": "REH-HM-006",
    },
    {
        "id": "p17",
        "slug": "ashford-side-table",
        "name": "Ashford Oak Side Table",
        "category": "Home",
        "categorySlug": "home-living",
        "images": ["images/home-living/wooden-side-table-001.jpg"],
        "imageAlt": "Small oak side table with a round top and tapered legs",
        "description": "A rectangular elm console with a quiet top — useful in an entry or behind a sofa, with room for a lamp, a tray, and the day's mail.",
        "features": ["Solid oak top", "Tapered legs", "Natural oil finish", "No-tool assembly"],
        "specifications": {"Diameter": "18 in", "Height": "22 in", "Material": "Oak", "Finish": "Natural oil"},
        "price": 248.00,
        "rating": 4.6,
        "reviews": 63,
        "stock": 22,
        "sku": "REH-HM-007",
    },
    {
        "id": "p18",
        "slug": "beeswax-scented-candle",
        "name": "Orchard Beeswax Candle",
        "category": "Home",
        "categorySlug": "home-living",
        "images": ["images/gifts-lifestyle/scented-candle-001.jpg", "images/gifts-lifestyle/scented-candle-002.jpg"],
        "imageAlt": "Scented candle in a cream vessel with a wooden wick",
        "description": "A soy-and-beeswax candle scented with orchard wood, bergamot, and a little cedar. A 55-hour burn for evening tables.",
        "features": ["Soy and beeswax blend", "Wooden wick", "55-hour burn", "Reusable vessel"],
        "specifications": {"Wax": "Soy / beeswax", "Burn Time": "55 hours", "Scent": "Orchard wood + cedar", "Color": "Cream"},
        "price": 38.00,
        "rating": 4.8,
        "reviews": 187,
        "stock": 110,
        "bestseller": True,
        "newArrival": True,
        "sku": "REH-HM-008",
    },
    # lighting
    {
        "id": "p19",
        "slug": "celadon-ceramic-lamp",
        "name": "Celadon Ceramic Table Lamp",
        "category": "Lighting",
        "categorySlug": "lighting",
        "images": ["images/home-living/ceramic-table-lamp-001.jpg", "images/home-living/ceramic-table-lamp-002.jpg"],
        "imageAlt": "Ceramic table lamp with a linen shade and muted green glaze",
        "description": "A glazed ceramic lamp with a linen drum shade — warm, directional light for a bedside or a narrow console.",
        "features": ["Ceramic base", "Linen drum shade", "In-line switch", "LED-ready socket"],
        "specifications": {"Height": "22 in", "Shade": "Linen", "Socket": "E26", "Color": "Celadon / cream"},
        "price": 158.00,
        "rating": 4.7,
        "reviews": 81,
        "stock": 36,
        "featured": True,
        "sku": "REH-LT-002",
    },
    {
        "id": "p20",
        "slug": "arc-floor-lamp",
        "name": "North Arc Floor Lamp",
        "category": "Lighting",
        "categorySlug": "lighting",
        "images": ["images/home-living/arc-floor-lamp-001.jpg"],
        "imageAlt": "Standing floor lamp with a slender stem and fabric shade",
        "description": "A slender floor lamp that throws a pool of light over a chair without crowding the room. Matte graphite stem, linen shade.",
        "features": ["Matte graphite stem", "Linen shade", "Foot switch", "Weighted base"],
        "specifications": {"Height": "62 in", "Finish": "Graphite", "Shade": "Linen", "Bulb": "E26 LED"},
        "price": 228.00,
        "rating": 4.6,
        "reviews": 54,
        "stock": 19,
        "sku": "REH-LT-003",
    },
    # kitchen
    {
        "id": "p21",
        "slug": "buckingham-stoneware-plates",
        "name": "Buckingham Stoneware Plates",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/kitchen-dining/stoneware-dinner-plate-001.jpg", "images/kitchen-dining/stoneware-dinner-plate-002.jpg"],
        "imageAlt": "Set of stoneware dinner plates in a warm speckled glaze",
        "description": "A set of four dinner plates in a speckled oatmeal glaze, with a gentle rim that feels good in the hand and stacks without fuss.",
        "features": ["Set of 4", "Microwave safe", "Dishwasher safe", "Reactive glaze"],
        "specifications": {"Pieces": "4 dinner plates", "Diameter": "10.5 in", "Material": "Stoneware", "Color": "Speckled oatmeal"},
        "price": 72.00,
        "rating": 4.8,
        "reviews": 134,
        "stock": 48,
        "featured": True,
        "bestseller": True,
        "sku": "REH-KD-003",
    },
    {
        "id": "p22",
        "slug": "harvest-serving-bowl",
        "name": "Harvest Serving Bowl",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/kitchen-dining/serving-bowl-001.jpg"],
        "imageAlt": "Large ceramic serving bowl in a warm earth glaze",
        "description": "A generous ceramic bowl for salads, fruit, or a Sunday roast’s extras. The glaze shifts slightly from clay to cream.",
        "features": ["3.5-quart capacity", "Chip-resistant rim", "Oven to 400°F", "Hand-finished glaze"],
        "specifications": {"Capacity": "3.5 qt", "Material": "Ceramic", "Diameter": "11 in", "Color": "Warm clay"},
        "price": 58.00,
        "rating": 4.7,
        "reviews": 77,
        "stock": 40,
        "sku": "REH-KD-004",
    },
    {
        "id": "p23",
        "slug": "matte-flatware-set",
        "name": "Matte Flatware Set",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/kitchen-dining/cutlery-set-001.jpg"],
        "imageAlt": "Matte stainless steel flatware arranged on linen",
        "description": "A 20-piece service for four in brushed stainless — quietly weighted, with a matte finish that hides fingerprints.",
        "features": ["Service for 4", "18/10 stainless", "Matte finish", "Dishwasher safe"],
        "specifications": {"Pieces": "20", "Material": "18/10 stainless steel", "Finish": "Brushed matte", "Color": "Graphite silver"},
        "price": 89.00,
        "rating": 4.6,
        "reviews": 102,
        "stock": 44,
        "sku": "REH-KD-005",
    },
    {
        "id": "p24",
        "slug": "stemware-wine-glasses",
        "name": "Estate Stemware Set",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/kitchen-dining/wine-glass-001.jpg"],
        "imageAlt": "Clear wine glasses with a slender stem on a tabletop",
        "description": "A set of four thin-walled glasses with a comfortable bowl for weeknight wine and Saturday dinners alike.",
        "features": ["Set of 4", "Lead-free crystal", "Dishwasher safe", "16 oz bowl"],
        "specifications": {"Pieces": "4", "Capacity": "16 oz", "Material": "Lead-free crystal", "Color": "Clear"},
        "price": 54.00,
        "rating": 4.7,
        "reviews": 91,
        "stock": 60,
        "sku": "REH-KD-006",
    },
    {
        "id": "p25",
        "slug": "everyday-ceramic-mug",
        "name": "Everyday Ceramic Mug",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/kitchen-dining/ceramic-mug-001.jpg", "images/kitchen-dining/ceramic-mug-002.jpg"],
        "imageAlt": "Speckled ceramic mug with a generous handle",
        "description": "A 12-ounce mug with a generous handle and a speckled glaze that belongs on a desk as easily as a breakfast table.",
        "features": ["12 oz capacity", "Comfort handle", "Microwave safe", "Sold individually"],
        "specifications": {"Capacity": "12 oz", "Material": "Stoneware", "Dishwasher": "Yes", "Color": "Speckled cream"},
        "price": 18.00,
        "rating": 4.8,
        "reviews": 246,
        "stock": 140,
        "bestseller": True,
        "sku": "REH-KD-007",
    },
    {
        "id": "p26",
        "slug": "steep-ceramic-teapot",
        "name": "Steep Ceramic Teapot",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/kitchen-dining/teapot-001.jpg"],
        "imageAlt": "Ceramic teapot with a lid and a softly rounded body",
        "description": "A 24-ounce ceramic teapot with a built-in infuser for loose leaf — sized for two cups and a slow afternoon.",
        "features": ["24 oz capacity", "Stainless infuser", "Drip-free spout", "Lid rest"],
        "specifications": {"Capacity": "24 oz", "Material": "Ceramic + stainless", "Serves": "2", "Color": "Warm white"},
        "price": 46.00,
        "rating": 4.6,
        "reviews": 68,
        "stock": 38,
        "newArrival": True,
        "sku": "REH-KD-008",
    },
    {
        "id": "p27",
        "slug": "walnut-serving-board",
        "name": "Walnut Serving Board",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/kitchen-dining/wooden-cutting-board-001.jpg", "images/kitchen-dining/wooden-cutting-board-002.jpg"],
        "imageAlt": "Walnut wood serving board with a live, smooth grain",
        "description": "A thick walnut board for cheese, bread, or a roast. Food-safe oil finish, juice groove, and a shape that sits well on a table.",
        "features": ["Solid walnut", "Juice groove", "Food-safe oil", "18 in length"],
        "specifications": {"Length": "18 in", "Material": "Walnut", "Finish": "Mineral oil", "Color": "Warm walnut"},
        "price": 68.00,
        "rating": 4.9,
        "reviews": 119,
        "stock": 33,
        "featured": True,
        "sku": "REH-KD-009",
    },
    {
        "id": "p28",
        "slug": "hearth-cast-iron-skillet",
        "name": "Hearth Cast Iron Skillet",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/kitchen-dining/cast-iron-skillet-001.jpg"],
        "imageAlt": "Pre-seasoned cast iron skillet on a dark kitchen surface",
        "description": "A 10.5-inch pre-seasoned skillet that moves from hob to oven. Built for weeknight frittatas and the occasional apple crisp.",
        "features": ["Pre-seasoned", "Oven to 500°F", "Helper handle", "Made to last"],
        "specifications": {"Diameter": "10.5 in", "Material": "Cast iron", "Seasoning": "Vegetable oil", "Color": "Black"},
        "price": 42.00,
        "rating": 4.8,
        "reviews": 208,
        "stock": 52,
        "bestseller": True,
        "sku": "REH-KD-010",
    },
    {
        "id": "p29",
        "slug": "morning-pour-over-set",
        "name": "Morning Pour-Over Set",
        "category": "Kitchen & Dining",
        "categorySlug": "kitchen-dining",
        "images": ["images/gifts-lifestyle/pour-over-coffee-set-001.jpg"],
        "imageAlt": "Pour-over coffee dripper, carafe, and filter set",
        "description": "A glass carafe and ceramic dripper with filters — a quieter ritual than a machine, and a better cup for one or two.",
        "features": ["Ceramic dripper", "600ml carafe", "40 filters included", "Heat-safe glass"],
        "specifications": {"Carafe": "600ml", "Dripper": "Ceramic", "Filters": "40", "Color": "Clear / cream"},
        "price": 52.00,
        "rating": 4.7,
        "reviews": 88,
        "stock": 47,
        "newArrival": True,
        "sku": "REH-KD-011",
    },
    # organization
    {
        "id": "p30",
        "slug": "seagrass-storage-baskets",
        "name": "Seagrass Storage Baskets",
        "category": "Organization",
        "categorySlug": "organization",
        "images": ["images/home-living/woven-storage-basket-001.jpg", "images/home-living/woven-storage-basket-002.jpg"],
        "imageAlt": "Woven seagrass storage baskets with integrated handles",
        "description": "A nested pair of seagrass baskets for blankets, kindling, or the odds and ends that collect by the stairs.",
        "features": ["Set of 2 nested", "Seagrass weave", "Integrated handles", "Collapsible rims"],
        "specifications": {"Material": "Seagrass", "Sizes": "Large + medium", "Handles": "Woven", "Color": "Natural"},
        "price": 54.00,
        "rating": 4.6,
        "reviews": 73,
        "stock": 58,
        "sku": "REH-OR-001",
    },
    {
        "id": "p31",
        "slug": "linen-laundry-hamper",
        "name": "Linen Laundry Hamper",
        "category": "Organization",
        "categorySlug": "organization",
        "images": ["images/home-living/laundry-hamper-001.jpg"],
        "imageAlt": "Upright linen laundry hamper with a natural frame",
        "description": "A ventilated hamper with a removable linen bag — tall enough for a week of clothes, quiet enough for an open bathroom.",
        "features": ["Removable liner", "Ventilated sides", "Carry handles", "Collapses for storage"],
        "specifications": {"Height": "26 in", "Material": "Linen + wood", "Liner": "Machine washable", "Color": "Natural / oatmeal"},
        "price": 64.00,
        "rating": 4.5,
        "reviews": 61,
        "stock": 35,
        "sku": "REH-OR-002",
    },
    {
        "id": "p32",
        "slug": "entry-coat-hooks",
        "name": "Entry Coat Hooks",
        "category": "Organization",
        "categorySlug": "organization",
        "images": ["images/home-living/coat-hooks-001.jpg"],
        "imageAlt": "Wall-mounted wooden coat hooks in a row",
        "description": "A row of solid-wood hooks for coats, bags, and the dog lead — hardware included, spaced for a narrow hall.",
        "features": ["Solid wood", "Four hooks", "Wall hardware included", "18 in rail"],
        "specifications": {"Length": "18 in", "Hooks": "4", "Material": "Oak + iron", "Finish": "Oil / black"},
        "price": 42.00,
        "rating": 4.6,
        "reviews": 84,
        "stock": 66,
        "sku": "REH-OR-003",
    },
    # outdoor
    {
        "id": "p33",
        "slug": "weekend-picnic-basket",
        "name": "Weekend Picnic Basket",
        "category": "Outdoor Living",
        "categorySlug": "outdoor-living",
        "images": ["images/outdoor/picnic-basket-001.jpg"],
        "imageAlt": "Wicker picnic basket with leather straps and a lid",
        "description": "A lidded picnic basket with leather straps and room for plates, a bottle, and lunch for two — made for lawns, not trailheads.",
        "features": ["Wicker body", "Leather straps", "Interior ties", "Serves two"],
        "specifications": {"Material": "Wicker + leather", "Capacity": "2 person", "Lid": "Hinged", "Color": "Natural / tan"},
        "price": 98.00,
        "rating": 4.7,
        "reviews": 52,
        "stock": 24,
        "featured": True,
        "sku": "REH-OD-001",
    },
    {
        "id": "p34",
        "slug": "meadow-picnic-blanket",
        "name": "Meadow Picnic Blanket",
        "category": "Outdoor Living",
        "categorySlug": "outdoor-living",
        "images": ["images/outdoor/picnic-blanket-001.jpg", "images/outdoor/picnic-blanket-002.jpg"],
        "imageAlt": "Folded outdoor picnic blanket with a water-resistant backing",
        "description": "A 60×70 woven blanket with a water-resistant backing and leather carry strap. Soft enough for a lawn, practical enough for a gravel terrace.",
        "features": ["Water-resistant back", "Leather strap", "Machine-washable face", "60×70 in"],
        "specifications": {"Size": "60×70 in", "Face": "Acrylic weave", "Back": "Waterproof PE", "Color": "Sand / sage"},
        "price": 72.00,
        "rating": 4.8,
        "reviews": 97,
        "stock": 43,
        "bestseller": True,
        "newArrival": True,
        "sku": "REH-OD-002",
    },
    {
        "id": "p35",
        "slug": "terrace-fire-bowl",
        "name": "Terrace Fire Bowl",
        "category": "Outdoor Living",
        "categorySlug": "outdoor-living",
        "images": ["images/outdoor/fire-pit-001.jpg"],
        "imageAlt": "Low metal fire bowl for a terrace or garden gathering",
        "description": "A low steel fire bowl for cool evenings on the terrace. Sized for a small gathering, not a campground.",
        "features": ["Steel bowl", "Spark screen", "Poker included", "27 in diameter"],
        "specifications": {"Diameter": "27 in", "Material": "Steel", "Includes": "Screen + poker", "Color": "Matte black"},
        "price": 189.00,
        "rating": 4.6,
        "reviews": 39,
        "stock": 16,
        "sku": "REH-OD-003",
    },
    {
        "id": "p36",
        "slug": "garden-watering-can",
        "name": "Garden Watering Can",
        "category": "Outdoor Living",
        "categorySlug": "outdoor-living",
        "images": ["images/outdoor/watering-can-001.jpg"],
        "imageAlt": "Metal garden watering can with a long spout and rose",
        "description": "A two-gallon galvanized can with a removable rose — balanced for beds, pots, and the herbs by the kitchen door.",
        "features": ["2-gallon capacity", "Removable rose", "Galvanized steel", "Comfort handle"],
        "specifications": {"Capacity": "2 gal", "Material": "Galvanized steel", "Rose": "Removable", "Color": "Zinc"},
        "price": 36.00,
        "rating": 4.5,
        "reviews": 64,
        "stock": 51,
        "sku": "REH-OD-004",
    },
    # travel
    {
        "id": "p37",
        "slug": "east-weekender",
        "name": "East Weekender Bag",
        "category": "Travel",
        "categorySlug": "travel",
        "images": ["images/travel-bags/weekender-duffel-bag-001.jpg"],
        "imageAlt": "Canvas weekender duffel bag with leather handles",
        "description": "A canvas-and-leather weekender that holds two nights without looking like luggage. Interior pocket, trolley sleeve, and a shoulder strap.",
        "features": ["Waxed canvas", "Leather handles", "Trolley sleeve", "Shoulder strap"],
        "specifications": {"Volume": "40L", "Material": "Canvas + leather", "Carry": "Handles + strap", "Color": "Taupe / tan"},
        "price": 178.00,
        "rating": 4.8,
        "reviews": 71,
        "stock": 29,
        "featured": True,
        "bestseller": True,
        "sku": "REH-TR-001",
    },
    {
        "id": "p38",
        "slug": "canvas-daypack",
        "name": "Canvas Daypack",
        "category": "Travel",
        "categorySlug": "travel",
        "images": ["images/travel-bags/canvas-daypack-001.jpg"],
        "imageAlt": "Structured canvas daypack in a dark olive tone",
        "description": "A structured 18-liter daypack for markets, trains, and the office. Padded laptop sleeve and a quiet, unbranded face.",
        "features": ["18L capacity", "13–15 in laptop sleeve", "Waxed canvas", "Adjustable straps"],
        "specifications": {"Volume": "18L", "Laptop": "Up to 15 in", "Material": "Waxed canvas", "Color": "Olive"},
        "price": 128.00,
        "rating": 4.7,
        "reviews": 83,
        "stock": 37,
        "sku": "REH-TR-002",
    },
    {
        "id": "p39",
        "slug": "leather-crossbody",
        "name": "Leather Crossbody",
        "category": "Travel",
        "categorySlug": "travel",
        "images": ["images/travel-bags/crossbody-bag-001.jpg", "images/travel-bags/crossbody-bag-002.jpg"],
        "imageAlt": "Compact leather crossbody bag with an adjustable strap",
        "description": "A compact leather bag for keys, a phone, and a slim wallet — the everyday carry that does not need a backpack.",
        "features": ["Full-grain leather", "Adjustable strap", "Zip pocket", "Magnetic flap"],
        "specifications": {"Material": "Leather", "Wear": "Crossbody / shoulder", "Color": "Cognac", "Hardware": "Antique brass"},
        "price": 148.00,
        "rating": 4.8,
        "reviews": 94,
        "stock": 31,
        "newArrival": True,
        "sku": "REH-TR-003",
    },
    # apparel
    {
        "id": "p40",
        "slug": "merino-crew-sweater",
        "name": "Merino Crew Sweater",
        "category": "Apparel",
        "categorySlug": "apparel",
        "images": ["images/apparel/knit-sweater-001.jpg", "images/apparel/knit-sweater-002.jpg"],
        "imageAlt": "Fine merino crewneck sweater in a muted oatmeal knit",
        "description": "A fine merino crewneck that layers under a coat or sits alone on a cool morning. Regular fit, ribbed cuffs, no logos.",
        "features": ["100% merino", "Regular fit", "Ribbed cuff and hem", "Machine wash wool"],
        "specifications": {"Material": "Merino wool", "Fit": "Regular", "Care": "Wool cycle", "Color": "Oatmeal"},
        "price": 128.00,
        "rating": 4.7,
        "reviews": 76,
        "stock": 42,
        "featured": True,
        "sku": "REH-AP-001",
    },
    {
        "id": "p41",
        "slug": "organic-cotton-tee",
        "name": "Organic Cotton Tee",
        "category": "Apparel",
        "categorySlug": "apparel",
        "images": ["images/apparel/cotton-tshirt-001.jpg", "images/apparel/cotton-tshirt-002.jpg"],
        "imageAlt": "Folded organic cotton t-shirt in a natural off-white",
        "description": "A midweight organic cotton tee with a slightly relaxed shoulder. The everyday layer that looks finished, not athletic.",
        "features": ["Organic cotton", "Midweight jersey", "Set-in sleeves", "Pre-shrunk"],
        "specifications": {"Material": "100% organic cotton", "Weight": "180 GSM", "Fit": "Relaxed regular", "Color": "Natural"},
        "price": 38.00,
        "rating": 4.6,
        "reviews": 154,
        "stock": 90,
        "bestseller": True,
        "sku": "REH-AP-002",
    },
    {
        "id": "p42",
        "slug": "utility-overshirt",
        "name": "Utility Overshirt",
        "category": "Apparel",
        "categorySlug": "apparel",
        "images": ["images/apparel/casual-overshirt-001.jpg"],
        "imageAlt": "Tailored casual overshirt in a solid earth-tone cloth",
        "description": "A cotton overshirt with two chest pockets and a straight hem — the layer between a sweater and a proper jacket.",
        "features": ["Cotton twill", "Chest pockets", "Corozo buttons", "Straight hem"],
        "specifications": {"Material": "Cotton twill", "Fit": "Regular", "Pockets": "2 chest", "Color": "Warm olive"},
        "price": 98.00,
        "rating": 4.7,
        "reviews": 59,
        "stock": 34,
        "newArrival": True,
        "sku": "REH-AP-003",
    },
    # personal / accessories extra
    {
        "id": "p43",
        "slug": "wool-wrap-scarf",
        "name": "Wool Wrap Scarf",
        "category": "Accessories",
        "categorySlug": "accessories",
        "images": ["images/accessories/wool-scarf-001.jpg"],
        "imageAlt": "Soft wool wrap scarf in a muted oatmeal knit",
        "description": "A generous merino-blend wrap, light enough for a spring evening and warm enough for a December walk into town.",
        "features": ["Merino blend", "70×28 in", "Fringe edge", "Hand wash"],
        "specifications": {"Material": "Merino blend", "Size": "70×28 in", "Care": "Hand wash", "Color": "Oatmeal"},
        "price": 58.00,
        "rating": 4.8,
        "reviews": 67,
        "stock": 48,
        "sku": "REH-AC-003",
    },
    {
        "id": "p44",
        "slug": "olive-branch-soap",
        "name": "Olive Branch Soap Set",
        "category": "Personal",
        "categorySlug": "personal",
        "images": ["images/gifts-lifestyle/soap-bar-set-001.jpg"],
        "imageAlt": "Set of natural soap bars stacked on linen",
        "description": "Three cold-process bars scented with olive leaf, bergamot, and unscented oat. Wrapped for the guest bath or a small gift.",
        "features": ["3 bars", "Cold-process", "Olive oil base", "Paper wrap"],
        "specifications": {"Bars": "3 × 4 oz", "Base": "Olive oil", "Scents": "Olive, bergamot, oat", "Color": "Natural"},
        "price": 24.00,
        "rating": 4.6,
        "reviews": 112,
        "stock": 86,
        "sku": "REH-PR-004",
    },
    {
        "id": "p45",
        "slug": "quiet-hours-perfume",
        "name": "Quiet Hours Perfume",
        "category": "Personal",
        "categorySlug": "personal",
        "images": ["images/gifts-lifestyle/perfume-bottle-001.jpg"],
        "imageAlt": "Glass perfume bottle with a refined stopper",
        "description": "A small-batch eau de parfum with fig leaf, cedar, and a little smoke. Fifty milliliters in a glass bottle meant to sit on a dresser.",
        "features": ["50ml eau de parfum", "Fig leaf + cedar", "Glass bottle", "Made in small batches"],
        "specifications": {"Volume": "50ml", "Type": "Eau de parfum", "Notes": "Fig, cedar, smoke", "Color": "Clear / glass"},
        "price": 86.00,
        "rating": 4.7,
        "reviews": 48,
        "stock": 28,
        "newArrival": True,
        "sku": "REH-PR-005",
    },
    # workspace
    {
        "id": "p46",
        "slug": "linen-hardcover-journal",
        "name": "Linen Hardcover Journal",
        "category": "Workspace",
        "categorySlug": "workspace",
        "images": ["images/office-desk/hardcover-notebook-001.jpg", "images/office-desk/hardcover-notebook-002.jpg"],
        "imageAlt": "Linen-bound hardcover journal with cream paper",
        "description": "A cloth-bound journal with cream laid paper and a ribbon marker. A5, 192 pages, numbered — for lists, letters, and the week ahead.",
        "features": ["A5 cloth bound", "192 numbered pages", "Ribbon marker", "Lay-flat binding"],
        "specifications": {"Size": "A5", "Pages": "192", "Paper": "100 gsm cream", "Color": "Sage linen"},
        "price": 32.00,
        "rating": 4.8,
        "reviews": 129,
        "stock": 74,
        "bestseller": True,
        "sku": "REH-WS-001",
    },
    {
        "id": "p47",
        "slug": "brass-fountain-pen",
        "name": "Brass Fountain Pen",
        "category": "Workspace",
        "categorySlug": "workspace",
        "images": ["images/office-desk/fountain-pen-001.jpg"],
        "imageAlt": "Brass fountain pen with a fine nib",
        "description": "A balanced brass fountain pen that darkens with use. Fine nib, converter included, and a cap that posts securely.",
        "features": ["Solid brass", "Fine steel nib", "Converter included", "Posts while writing"],
        "specifications": {"Body": "Brass", "Nib": "Fine steel", "Fill": "Cartridge / converter", "Color": "Raw brass"},
        "price": 64.00,
        "rating": 4.7,
        "reviews": 55,
        "stock": 39,
        "sku": "REH-WS-002",
    },
    {
        "id": "p48",
        "slug": "weekly-linen-planner",
        "name": "Weekly Linen Planner",
        "category": "Workspace",
        "categorySlug": "workspace",
        "images": ["images/office-desk/weekly-planner-001.jpg"],
        "imageAlt": "Open weekly planner with a linen cover",
        "description": "An undated weekly planner with a linen wrap cover — one week to a spread, with space for meals, lists, and nothing extra.",
        "features": ["Undated weeks", "Linen wrap", "Lay-flat", "12-month capacity"],
        "specifications": {"Format": "Weekly undated", "Cover": "Linen", "Pages": "144", "Color": "Parchment"},
        "price": 28.00,
        "rating": 4.5,
        "reviews": 72,
        "stock": 61,
        "sku": "REH-WS-003",
    },
    # tech (present, not dominant)
    {
        "id": "p49",
        "slug": "clothbound-e-reader",
        "name": "Clothbound E-Reader",
        "category": "Technology",
        "categorySlug": "technology",
        "images": ["images/electronics/e-reader-001.jpg"],
        "imageAlt": "Slim e-reader with a paper-like display on a table",
        "description": "A glare-free 6-inch reader with weeks of battery and a fabric case. For the train, the porch, and the hour before sleep.",
        "features": ["6 in glare-free display", "Weeks of battery", "Fabric case included", "Adjustable warmth"],
        "specifications": {"Display": "6 in E-Ink", "Storage": "16GB", "Battery": "Up to 6 weeks", "Color": "Charcoal"},
        "price": 139.00,
        "rating": 4.6,
        "reviews": 88,
        "stock": 26,
        "sku": "REH-TC-001",
    },
    {
        "id": "p50",
        "slug": "walnut-turntable",
        "name": "Walnut Record Turntable",
        "category": "Technology",
        "categorySlug": "technology",
        "images": ["images/electronics/turntable-001.jpg"],
        "imageAlt": "Belt-drive record turntable with a walnut plinth",
        "description": "A belt-drive turntable with a walnut plinth and a preamp built in — ready for a pair of speakers without extra boxes.",
        "features": ["Belt drive", "Built-in preamp", "Walnut plinth", "Dust cover"],
        "specifications": {"Drive": "Belt", "Speeds": "33 / 45 RPM", "Preamp": "Switchable", "Color": "Walnut"},
        "price": 329.00,
        "rating": 4.8,
        "reviews": 46,
        "stock": 14,
        "featured": True,
        "sku": "REH-TC-002",
    },
    # fitness extra + gifts + everyday
    {
        "id": "p51",
        "slug": "cork-yoga-block",
        "name": "Cork Yoga Block",
        "category": "Fitness & Wellness",
        "categorySlug": "fitness-wellness",
        "images": ["images/fitness-wellness/yoga-block-001.jpg"],
        "imageAlt": "Natural cork yoga block on a studio surface",
        "description": "A dense natural cork block with eased edges — stable for floor work, and better looking than foam on an open shelf.",
        "features": ["Natural cork", "Eased edges", "9×6×4 in", "No-slip texture"],
        "specifications": {"Size": "9×6×4 in", "Material": "Cork", "Weight": "1.4 lb", "Color": "Natural"},
        "price": 22.00,
        "rating": 4.6,
        "reviews": 81,
        "stock": 70,
        "sku": "REH-FW-003",
    },
    {
        "id": "p52",
        "slug": "considered-gift-box",
        "name": "The Considered Gift Box",
        "category": "Gifts",
        "categorySlug": "gifts",
        "images": ["images/gifts-lifestyle/gift-box-001.jpg", "images/gifts-lifestyle/gift-box-002.jpg"],
        "imageAlt": "Ribbon-tied gift box in a muted cream finish",
        "description": "A ready-to-give box with the orchard candle, olive soap, and a linen journal. Wrapped in cream board with a cotton ribbon.",
        "features": ["3 curated pieces", "Ready to give", "Cotton ribbon", "Reusable box"],
        "specifications": {"Includes": "Candle, soap, journal", "Wrap": "Cream board", "Occasion": "Housewarming / thanks", "Color": "Ivory"},
        "price": 96.00,
        "salePrice": 84.00,
        "rating": 4.9,
        "reviews": 37,
        "stock": 22,
        "badge": "Sale",
        "sku": "REH-GF-001",
    },
    {
        "id": "p53",
        "slug": "estate-tea-collection",
        "name": "Estate Tea Collection",
        "category": "Gifts",
        "categorySlug": "gifts",
        "images": ["images/gifts-lifestyle/tea-gift-set-001.jpg"],
        "imageAlt": "Assorted loose-leaf tea tins in a gift presentation",
        "description": "Four small tins — breakfast black, garden mint, chamomile, and a lightly smoked oolong — for a cupboard or a host.",
        "features": ["4 loose-leaf tins", "15 cups each", "Paper tasting notes", "Reusable tins"],
        "specifications": {"Tins": "4", "Type": "Loose leaf", "Servings": "15 per tin", "Color": "Assorted"},
        "price": 42.00,
        "rating": 4.7,
        "reviews": 64,
        "stock": 45,
        "sku": "REH-GF-002",
    },
    {
        "id": "p54",
        "slug": "commuter-tumbler",
        "name": "Commuter Tumbler",
        "category": "Everyday",
        "categorySlug": "everyday",
        "images": ["images/kitchen-dining/insulated-travel-tumbler-001.jpg"],
        "imageAlt": "Insulated travel tumbler in matte stainless steel",
        "description": "A 16-ounce double-wall tumbler that keeps coffee hot through a morning and water cold through an afternoon garden.",
        "features": ["16 oz", "Double-wall stainless", "Slide lid", "Fits most cup holders"],
        "specifications": {"Capacity": "16 oz", "Material": "Stainless steel", "Insulation": "Vacuum", "Color": "Brushed steel"},
        "price": 34.00,
        "rating": 4.6,
        "reviews": 143,
        "stock": 88,
        "bestseller": True,
        "sku": "REH-EV-001",
    },
]


def ts_str(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def ts_list(items: list[str]) -> str:
    inner = ", ".join(f'"{ts_str(i)}"' for i in items)
    return f"[{inner}]"


def ts_spec(spec: dict[str, str]) -> str:
    parts = [f'"{ts_str(k)}": "{ts_str(v)}"' for k, v in spec.items()]
    return "{ " + ", ".join(parts) + " }"


def bool_or_omit(key: str, product: dict) -> str:
    if product.get(key):
        return f"    {key}: true,\n"
    return ""


def main() -> None:
    DEST.mkdir(parents=True, exist_ok=True)
    used_library = []
    missing = []
    reused = 0

    for product in CATALOG:
        if product.get("reused"):
            reused += 1
        public_images = []
        if product.get("keep_existing"):
            for name in product["keep_existing"]:
                src = DEST / name
                if not src.is_file():
                    missing.append(str(src))
                public_images.append(f"/products/{name}")
        else:
            for idx, rel in enumerate(product["images"], start=1):
                src = LIBRARY / rel
                if not src.is_file():
                    missing.append(str(src))
                    continue
                dest_name = f"{product['slug']}-{idx}.jpg"
                dest = DEST / dest_name
                shutil.copy2(src, dest)
                if dest.stat().st_size == 0:
                    missing.append(f"empty:{dest}")
                public_images.append(f"/products/{dest_name}")
                used_library.append(rel)
        product["_public"] = public_images

    if missing:
        raise SystemExit("Missing images:\n" + "\n".join(missing))

    dupes = [p for p, c in {x: used_library.count(x) for x in used_library}.items() if c > 1]
    if dupes:
        raise SystemExit("Duplicate library usage: " + ", ".join(dupes))

    lines = [
        'import { Product } from "@/types";',
        "",
        "export const products: Product[] = [",
    ]
    for product in CATALOG:
        lines.append("  {")
        lines.append(f'    id: "{product["id"]}",')
        lines.append(f'    slug: "{product["slug"]}",')
        lines.append(f'    name: "{ts_str(product["name"])}",')
        lines.append(f'    category: "{ts_str(product["category"])}",')
        lines.append(f'    categorySlug: "{product["categorySlug"]}",')
        lines.append(f"    images: {ts_list(product['_public'])},")
        lines.append(f'    imageAlt: "{ts_str(product["imageAlt"])}",')
        lines.append(f'    description: "{ts_str(product["description"])}",')
        lines.append(f"    features: {ts_list(product['features'])},")
        lines.append(f"    specifications: {ts_spec(product['specifications'])},")
        lines.append(f"    price: {product['price']:.2f},")
        if product.get("salePrice"):
            lines.append(f"    salePrice: {product['salePrice']:.2f},")
        lines.append(f"    rating: {product['rating']},")
        lines.append(f"    reviews: {product['reviews']},")
        lines.append(f"    stock: {product['stock']},")
        if product.get("badge"):
            lines.append(f'    badge: "{ts_str(product["badge"])}",')
        lines.append(bool_or_omit("featured", product))
        lines.append(bool_or_omit("bestseller", product))
        lines.append(bool_or_omit("newArrival", product))
        lines.append(f'    sku: "{product["sku"]}",')
        lines.append("  },")
    lines.append("];")
    lines.append("")
    lines.append(
        """export function getProductBySlug(slug: string): Product | undefined {
  return products.find((p) => p.slug === slug);
}

export function getProductById(id: string): Product | undefined {
  return products.find((p) => p.id === id);
}

export function getProductsByCategory(categorySlug: string): Product[] {
  return products.filter((p) => p.categorySlug === categorySlug);
}

export function getProductsBySlugs(slugs: readonly string[]): Product[] {
  return slugs
    .map((slug) => products.find((p) => p.slug === slug))
    .filter((p): p is Product => p !== undefined);
}

export function getFeaturedProducts(): Product[] {
  return products.filter((p) => p.featured);
}

export function getBestsellerProducts(): Product[] {
  return products.filter((p) => p.bestseller);
}

export function getNewArrivals(): Product[] {
  return products.filter((p) => p.newArrival);
}

export function getDealProducts(): Product[] {
  return products.filter((p) => p.salePrice);
}

export function searchProducts(query: string): Product[] {
  const q = query.toLowerCase().trim();
  if (!q) return products;
  return products.filter(
    (p) =>
      p.name.toLowerCase().includes(q) ||
      p.category.toLowerCase().includes(q) ||
      p.description.toLowerCase().includes(q)
  );
}

export function getRelatedProducts(product: Product, limit = 8): Product[] {
  return products
    .filter((p) => p.categorySlug === product.categorySlug && p.id !== product.id)
    .slice(0, limit);
}

export function getEffectivePrice(product: Product): number {
  return product.salePrice ?? product.price;
}
"""
    )

    out = PROJECT / "data/products.ts"
    text = "\n".join(line for line in lines if line is not None)
    # collapse extra blank lines from omitted flags
    while "\n\n    sku" in text:
        text = text.replace("\n\n    sku", "\n    sku")
    while "\n\n    featured" in text:
        text = text.replace("\n\n    featured", "\n    featured")
    while "\n\n    bestseller" in text:
        text = text.replace("\n\n    bestseller", "\n    bestseller")
    while "\n\n    newArrival" in text:
        text = text.replace("\n\n    newArrival", "\n    newArrival")
    out.write_text(text)
    print(f"Wrote {len(CATALOG)} products ({reused} reused, {len(CATALOG)-reused} new)")
    print(f"Copied {len(used_library)} library images")
    print(f"Reuse ratio: {reused/len(CATALOG):.1%}")


if __name__ == "__main__":
    main()
