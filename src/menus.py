# Menu content for The Phoenix Inn website, transcribed from the new owner's PDFs (Dec 2026).
# Menu keys: short = the name in the list of menus at the top of the "Our menus" section.
# Item keys: n = name, t = dietary tags, p = price, d = description, s = also served on Sundays,
#            g = by-the-glass prices (wine), x = extra line (add-ons),
#            fww = Fine Wine Wednesday wine (£5 off a bottle; shown with the little bottle, as in the printed wine list)

PDF_DIR = "/wp-content/uploads/2026/12/"  # the menu PDFs in the WordPress media library

FOOD_FOOTER = [
    "(v) vegetarian &middot; (ve) vegan &middot; (gf) gluten free &middot; o = option available, e.g. (gfo). "
    "Where we mark (v*, ve*, gf*) we cannot guarantee these dishes have been cooked in a fryer dedicated to vegetarian items.",
    "Where we state a weight, it&rsquo;s a raw weight; 1oz equals approximately 28 grams. Some of our fish and poultry dishes may contain bones.",
    "We cannot guarantee that any of our products are free from nuts or nut derivatives. All food is prepared in kitchens where nuts, gluten "
    "and other allergens could be present, and our menu descriptions cannot include all ingredients. If you have a food allergy, please let us "
    "know before ordering. Full allergen information is available.",
    "A discretionary service charge of 12% will be added to your bill.",
]

FESTIVE_FOOTER = [
    "All prices include VAT at the current rate. A discretionary 12.0% service charge will be added to your bill.",
    "For any allergies and intolerances, please advise a member of staff before ordering. Menu items subject to change due to availability.",
]

KIDS_XMAS = {"title": "Kids menu", "note": "Complimentary fruit juice on arrival", "cols": True, "items": [
    {"n": "Starter", "d": "Classic Creamy Tomato Soup (V) &middot; Sausage Roll &middot; Atlantic Cod Goujons"},
    {"n": "Mains", "d": "Free Range Crispy Chicken &middot; Traditional Roast Turkey &middot; Cheesy Macaroni (V)"},
    {"n": "Dessert", "d": "Kid&rsquo;s Christmas Pudding (GF) &middot; Pear &amp; Berry Crumble &middot; Belgian Waffle"},
]}

XMAS_STARTERS = [
    {"n": "Crayfish, Avocado &amp; Quail Egg Cocktail", "t": "GFO", "d": "Crayfish tails, creamy avocado, soft-boiled quail eggs, preserved lemon, dill &amp; Bloody Mary dressing"},
    {"n": "Roasted Squash &amp; Sage Soup", "t": "VE, GFO", "d": "Harissa drizzle, sunflower seed pesto, crispy onions &amp; toasted focaccia"},
    {"n": "Oak Chip Smoked Salmon", "t": "GFO", "d": "Horseradish pancake, dill cr&egrave;me fra&icirc;che, pickled beetroot, capers"},
    {"n": "Barbary Duck &amp; Chicken Terrine", "t": "GFO", "d": "Spiced plum chutney, cornichons, toasted brioche"},
]
XMAS_MAINS_REST = [
    {"n": "Dry-Aged Beef Fillet &amp; Braised Beef Rib en Cro&ucirc;te", "d": "Ch&acirc;teau potatoes, caramelised onion pur&eacute;e, glazed winter vegetables &amp; Madeira-morel jus"},
    {"n": "Artichoke en Cro&ucirc;te", "t": "V", "d": "Morel mushroom &amp; butter bean stew, roast squash &amp; sorrel"},
    {"n": "Pan-Roasted Wild Stone Bass", "t": "GF", "d": "Creamy spinach &amp; leeks, potatoes, crayfish &amp; caper butter"},
]
XMAS_DESSERTS = [
    {"n": "Raspberry &amp; Chocolate Pot", "t": "GF", "d": "Vanilla bean chantilly, mint &amp; raspberry sorbet"},
    {"n": "Clementine Panna Cotta", "t": "GFO", "d": "Cointreau, gingerbread crumbs &amp; candied fruits"},
    {"n": "Sticky Date &amp; Toffee Pudding", "d": "Warm date &amp; winter-spiced sponge, brandy butterscotch sauce, candied pecans &amp; clotted cream ice cream"},
    {"n": "Proper Boozy Xmas Pudding", "t": "GFO", "d": "Classic brandy butter sauce &amp; redcurrants"},
    {"n": "Artisan Festive Cheeseboard", "t": "GFO", "d": "Sourdough crackers, mulled wine-spiced fig chutney, grapes &amp; walnuts"},
]
WRAP_UP = {"title": "Wrap it up", "items": [{"n": "With Handcrafted Mince Pies"}]}

MENUS = [
    # ---------------------------------------------------------------- FOOD
    {"id": "main", "group": "food", "eyebrow": "Lunch &amp; dinner", "title": "Main Menu", "short": "Main menu",
     "pdf": "PHOENIX-WEB-MENU.pdf", "key": "sunday",
     "intro": "Seasonal British cooking, 28-day dry-aged steaks and proper pub classics.",
     "sections": [
        {"title": "While you wait", "note": "Green olives &amp; focaccia, padr&oacute;n peppers and halloumi fries: all three for &pound;19", "items": [
            {"n": "Green Olives &amp; Focaccia", "t": "ve", "p": "7.95", "s": 1},
            {"n": "Padr&oacute;n Peppers", "t": "ve, gf", "p": "5.75", "d": "smoked sea salt", "s": 1},
            {"n": "Halloumi Fries", "t": "v, gf", "p": "8.50", "d": "spiced tomato chutney, za&rsquo;atar", "s": 1},
            {"n": "Cocktail Pork Sausages", "p": "8.50", "d": "sticky honey &amp; triple mustard", "s": 1},
            {"n": "Korean Fried Cauliflower", "t": "v, ve", "p": "8.50", "d": "sweet &amp; spicy gochujang sauce, spring onion &amp; chilli", "s": 1},
            {"n": "Salt &amp; Pepper Squid", "p": "9.50", "d": "kimchi, garlic mayo, lemon &amp; spiced rub", "s": 1},
        ]},
        {"title": "To start", "items": [
            {"n": "Classic Freshwater Prawn Cocktail", "t": "gfo", "p": "12.95", "d": "succulent prawns, marie rose &amp; crunchy baby gem", "s": 1},
            {"n": "Devilled Lamb Kidneys", "t": "gfo", "p": "10.95", "d": "sourdough, english mustard &amp; watercress", "s": 1},
            {"n": "&rsquo;Nduja Scotch Egg", "p": "9.50", "d": "calabrian spicy sausage, smoked pepper &amp; lemon emulsion", "s": 1},
            {"n": "Hot Smoked Salmon P&acirc;t&eacute;", "t": "gfo", "p": "11.50", "d": "pickled cucumber, horseradish cream cheese, capers &amp; crusty bread", "s": 1},
            {"n": "Loaded Hummus", "t": "ve, gfo", "p": "9.75", "d": "spiced aubergine, stone baked flatbread, za&rsquo;atar", "s": 1},
            {"n": "Smooth Duck Liver Parfait", "t": "gfo", "p": "10.90", "d": "spiced plum comp&ocirc;te, pickled walnuts &amp; toasted brioche", "s": 1},
        ]},
        {"title": "Perfect to share", "items": [
            {"n": "The Farmhouse Charcuterie", "t": "gfo", "p": "23.50", "d": "san daniele prosciutto, salami finocchiona, mortadella, hummus, olives, crudit&eacute;s &amp; stone baked flatbread", "s": 1},
            {"n": "Hot Honey Baked Camembert", "t": "gfo", "p": "20.95", "d": "caramelised fig marmalade, roasted nuts &amp; cranberries, pickled gherkins, toasted house breads", "s": 1},
        ]},
        {"title": "Mains", "items": [
            {"n": "Chestnut Mushroom &amp; Spinach Risotto", "t": "gf, veo", "p": "12.50 / 17.50", "d": "toasted sunflower seeds, fragrant garlic &amp; chilli oil"},
            {"n": "Braised Beef Shin, Horseradish &amp; Jerusalem Artichoke", "t": "gf", "p": "22.50", "d": "slow-cooked beef shin, buttery horseradish mash, crisp jerusalem artichokes, garlic spinach &amp; rich red wine gravy"},
            {"n": "Brixham Market Fish &amp; Chips", "t": "gfo", "p": "13.50 / 19.50", "d": "ale battered fish, koffmann&rsquo;s chips, chunky tartare sauce, mushy peas &amp; curry sauce", "s": 1},
            {"n": "Suffolk Chicken and Ham Pie", "p": "18.50", "d": "shortcrust pie filled with tender chicken and ham in rich ale gravy, glazed carrots, english peas &amp; mash"},
            {"n": "Roasted Cornish Cod Loin", "t": "gf", "p": "21.50", "d": "saffron seafood chowder, braised fennel &amp; preserved lemon"},
            {"n": "Thick-Cut Pork Chop", "t": "gf", "p": "22.50", "d": "roast new potatoes, silky celeriac pur&eacute;e, crushed green peppercorn &amp; brandy cream sauce"},
            {"n": "Roasted Pav&eacute; of Salmon", "t": "gf", "p": "19.50", "d": "warm lentil &amp; chorizo stew, baby spinach &amp; buttered tenderstem broccoli"},
            {"n": "Jumbo King Prawns &amp; South Coast Mussel Stew", "p": "14.95 / 23.95", "d": "succulent prawns &amp; mussels cooked with &rsquo;nduja, tomatoes &amp; basil, aioli &amp; crusty sourdough"},
            {"n": "The Butcher&rsquo;s Sausage &amp; Mash", "p": "17.95", "d": "butcher&rsquo;s pork sausages, creamy mash, rosemary-roasted winter squash, battered onions &amp; proper pub gravy"},
            {"n": "The Phoenix Caesar", "t": "gfo", "p": "13.50", "d": "dressed gem &amp; romaine lettuce, parmesan shavings, anchovies &amp; grande croutons", "x": "add smoked salmon or grilled chicken +5.50", "s": 1},
            {"n": "Pumpkin &amp; Spiced Farro Salad", "t": "v, veo", "p": "15.95", "d": "roasted delica pumpkin, nutty farro, mixed lentils, baby spinach, heritage beetroot, garlic labneh, pomegranate, toasted seeds &amp; fresh herbs", "s": 1},
        ]},
        {"title": "Steaks", "note": "Our Aberdeen Angus and Hereford cross beef is 28-day dry-aged on the bone using Himalayan salt. Served with Koffmann&rsquo;s chips, grilled flat mushroom and watercress.", "items": [
            {"n": "Rump 10oz", "t": "gfo", "p": "25.50", "d": "packed full of flavour, a lean juicy steak"},
            {"n": "Ribeye 8oz", "t": "gfo", "p": "31.95", "d": "highly marbled with lots of fat, full-on beefy flavour!"},
            {"n": "Sirloin 12oz", "t": "gfo", "p": "34.95", "d": "the leanest cut of beef, tender &amp; juicy"},
            {"n": "Add Sauces", "p": "3.50", "d": "classic peppercorn / parsley &amp; garlic butter / proper jus"},
        ]},
        {"title": "Burgers", "note": "All our burgers are served with skin-on fries or mixed leaf salad. Gluten free buns available.", "items": [
            {"n": "The Smashed Burger", "t": "gfo", "p": "18.95", "d": "juicy ground steak patty, beef tomato, matured cheddar, lettuce &amp; gherkin relish", "x": "make it big boy: add crispy bacon &amp; stilton +2.50", "s": 1},
            {"n": "Korean Fried Chicken", "p": "17.50", "d": "crispy buttermilk fried chicken, garlicky emulsion, pickled jalape&ntilde;os &amp; crunchy lettuce", "s": 1},
            {"n": "Courgette &amp; Sweetcorn Fritter", "t": "gfo, veo", "p": "15.95", "d": "lemony chickpea hummus, ripened tomato, house pickles &amp; bitter leaves", "s": 1},
        ]},
        {"title": "Something to share", "cols": True, "items": [
            {"n": "Market Leaf Salad", "t": "ve, gf", "p": "4.95", "s": 1},
            {"n": "Skin-On Chips", "t": "gfo", "p": "4.95", "s": 1},
            {"n": "Mac n Cheese", "p": "6.25", "x": "add truffle +2.50", "s": 1},
            {"n": "Buttery Mash Potato", "t": "gf", "p": "5.50", "s": 1},
            {"n": "Sweet Potato Fries", "t": "gfo", "p": "5.25", "s": 1},
            {"n": "Seasonal Greens", "t": "gf, ve", "p": "4.95", "s": 1},
            {"n": "Battered Onion Rings", "t": "v", "p": "6.00", "s": 1},
            {"n": "Truffled Chips, Dusted Parmesan", "p": "6.25", "s": 1},
        ]},
     ], "footer": FOOD_FOOTER},

    # Sandwich Menu: wording and prices typed exactly as printed on Phoenix_Inn_Sandwich_Menu.pdf (Dec 2026)
    {"id": "sandwiches", "group": "food", "eyebrow": "Something lighter", "title": "Sandwich Menu", "short": "Sandwiches",
     "pdf": "Phoenix-Inn-Sandwich-Menu.pdf",
     "intro": "All sandwiches are served on thick sliced white or crusty sourdough roll.",
     "sections": [
        {"title": "The steak sandwich", "items": [
            {"n": "28-Day Aged Sirloin Steak Sandwich", "p": "15.50", "d": "4oz dry aged sirloin steak, caramelised onions, ripe tomato, lettuce with peppercorn sauce"},
        ]},
        {"title": "Sandwiches", "items": [
            {"n": "Ale Battered Fish Finger", "p": "11.25", "d": "Tartar sauce and lemon"},
            {"n": "Classic Smoked Salmon", "p": "12.95", "d": "Pickled cucumbers and lemony cream cheese"},
            {"n": "The Phoenix BLT", "p": "10.25", "d": "Bacon, lettuce, tomato and mustard mayonnaise"},
            {"n": "Matured Westcombe Cheddar", "p": "8.75", "d": "With fig and apple chutney"},
            {"n": "Pigs in Blanket", "p": "11.95", "d": "With brie and cranberry sauce"},
            {"n": "Proper Chip Butty", "p": "7.95"},
        ]},
        {"title": "Add-ons", "cols": True, "items": [
            {"n": "Bowl of Soup", "p": "4.95"},
            {"n": "Skin-on Fries", "p": "4.95"},
            {"n": "Sweet Potato Fries", "p": "5.25"},
            {"n": "Free-range Fried Hen&rsquo;s Egg", "p": "1.75"},
            {"n": "Mixed Leaf Market Salad", "p": "4.95"},
        ]},
     ],
     "footer": ["Food allergies and intolerances: please speak to our staff before placing your order."]},

    # Steak Night: wording and prices typed exactly as printed on Phoenix_Inn_Steak_Night_Final_A5.pdf (Dec 2026)
    {"id": "steak", "group": "food", "eyebrow": "Every Thursday", "title": "Steak Night", "short": "Steak Night",
     "pdf": "Phoenix_Inn_Steak_Night_Final_A5.pdf",
     "intro": "Enjoy a selection of prime steaks, expertly cooked and served with classic sides and sauces.",
     "sections": [
        {"title": "To share", "note": "Perfect for two, with a bottle of wine (can be upgraded to another wine)", "items": [
            {"n": "32oz Tomahawk", "p": "85.00", "d": "&ldquo;Dinosaur&rdquo; steak grilled on the bone for maximum flavour, best served medium &ndash; medium rare"},
        ]},
        {"title": "Steaks", "items": [
            {"n": "Flat Iron Steak", "p": "26.00", "d": "Tender and juicy, with a rich beefy flavour, cooked to your liking"},
            {"n": "8oz Sirloin Steak", "p": "30.00", "d": "A classic cut, rich in flavour, best enjoyed medium rare"},
            {"n": "10oz Rump", "p": "29.50", "d": "Lean steak, full of flavour, best enjoyed medium rare"},
        ]},
        {"title": "Sides &amp; sauces", "note": "All steaks are served with crispy chunky chips, battered onion rings &amp; dressed house salad", "items": [
            {"n": "Free-range Hen&rsquo;s Egg", "p": "1.75"},
            {"n": "Grilled King Prawns", "p": "5.00"},
            {"n": "Add Sauces", "p": "3.50", "d": "Red wine &amp; truffle jus &middot; Garlic &amp; herb butter &middot; Stilton cream sauce &middot; Classic peppercorn"},
        ]},
     ]},

    {"id": "puddings", "group": "food", "eyebrow": "To finish", "title": "Puddings &amp; Coffee", "short": "Puddings",
     "pdf": "PHOENIX-WEB-MENU.pdf", "key": "sunday",
     "sections": [
        {"title": "Puddings", "items": [
            {"n": "Spiced Pear &amp; Braeburn Apple Crumble", "t": "ve, gf", "p": "8.75", "d": "served with vanilla ice cream or warm custard", "s": 1},
            {"n": "Proper Sticky Toffee Pudding", "p": "8.50", "d": "muscovado butterscotch sauce, vanilla bean ice cream", "s": 1},
            {"n": "Burnt Basque Cheesecake", "p": "8.75", "d": "baked vanilla cheesecake, mulled berry comp&ocirc;te", "s": 1},
            {"n": "Pistachio &amp; Lemon Curd Pavlova", "t": "v, gf", "p": "8.50", "d": "whipped citrus lemon curd &amp; pistachio drizzle", "s": 1},
            {"n": "Black Forest Chocolate Brownie", "t": "gf", "p": "8.75", "d": "warm chocolate sauce, vanilla bean ice cream, cherry comp&ocirc;te &amp; golden honeycomb", "s": 1},
            {"n": "Farmhouse Cheeseboard", "p": "12.95", "d": "vintage lincolnshire poacher (unpasteurised cow&rsquo;s milk hard cheese, fruity and nutty), colston bassett (pasteurised cow&rsquo;s milk blue, creamy and rich) and dazel ash (pasteurised goat&rsquo;s milk cheese, smooth, creamy and mild), with spiced apricot chutney and crackers", "s": 1},
            {"n": "Affogato", "t": "v, gfo", "p": "7.50", "d": "vanilla bean ice cream, kimbo espresso, little biscuit", "x": "make it boozy: add a shot of liqueur for the perfect after-dinner treat", "s": 1},
        ]},
        {"title": "Nightcaps &amp; liqueurs", "cols": True, "items": [
            {"n": "Kahlua (20%)", "p": "4.50"},
            {"n": "Baileys (50ml, 17%)", "p": "5.00"},
            {"n": "Taylors 10yr Old Tawny Port (100ml, 20%)", "p": "5.10"},
            {"n": "Remy Martin VSOP (40%)", "p": "7.00"},
            {"n": "Amaretto (28%)", "p": "4.00"},
            {"n": "Limoncello (28%)", "p": "4.00"},
            {"n": "Courvoisier V.S Cognac (40%)", "p": "5.00"},
            {"n": "Grand Marnier (40%)", "p": "4.50"},
        ]},
        {"title": "Tea &amp; coffee", "cols": True, "items": [
            {"n": "Americano", "p": "4.00"},
            {"n": "Flat White", "p": "4.20"},
            {"n": "Espresso / Double", "p": "3.00 / 3.50"},
            {"n": "Macchiato / Double", "p": "2.70 / 4.20"},
            {"n": "Mocha", "p": "3.20"},
            {"n": "Cappuccino", "p": "4.20"},
            {"n": "Latte", "p": "4.20"},
            {"n": "Hot Chocolate", "p": "4.20"},
            {"n": "Pot of Tea for One", "p": "3.75"},
        ]},
     ], "footer": FOOD_FOOTER},

    {"id": "kids", "group": "food", "eyebrow": "For younger guests", "title": "Kids Menu", "short": "Kids",
     "pdf": "PHOENIX-KIDS-26-1.pdf",
     "intro": "The same great quality of our regular menu, simplified for your excited little folk!",
     "sections": [
        {"title": "To start", "items": [{"n": "Hummus &amp; Garden Veggie Sticks", "t": "ve", "p": "4.50"}]},
        {"title": "Mains", "items": [
            {"n": "Cheeseburger &amp; Fries", "p": "8.50"},
            {"n": "Mac &amp; Cheese, Gruyere &amp; Crumbs", "p": "8.50"},
            {"n": "Pigs in Blankets, Mash &amp; Peas", "p": "8.50"},
            {"n": "Battered Fish, Chips &amp; Peas", "p": "8.50"},
            {"n": "Crispy Herb Crusted Chicken, Chips &amp; Peas", "p": "8.50"},
        ]},
        {"title": "Crusty flatbread", "items": [
            {"n": "Margherita", "t": "v", "p": "8.50", "d": "fior di latte mozzarella, tomato sauce, basil"},
            {"n": "Pepperoni", "p": "9.00", "d": "pepperoni, tomato sauce &amp; fior di latte mozzarella"},
            {"n": "Chicken &amp; Pepper", "p": "9.00", "d": "free range chicken, tomato sauce &amp; mozzarella"},
        ]},
        {"title": "Little Sunday roasts", "note": "Served with seasonal vegetables, roast potatoes, Yorkshire pudding &amp; proper roast gravy.", "items": [
            {"n": "Beef, Lamb, Pork or Chicken", "p": "11.95"},
        ]},
        {"title": "Pudding", "items": [
            {"n": "Chocolate Belgian Waffles", "p": "5.50", "d": "vanilla pod ice cream, gooey chocolate"},
            {"n": "Selection of Ice Cream &amp; Sorbet", "t": "gf", "p": "2.00 a scoop", "d": "ask your server for today&rsquo;s flavours"},
        ]},
        {"title": "Drinks", "items": [{"n": "Glass of Juice", "p": "2.00", "d": "apple / orange / pineapple"}]},
     ], "footer": ["If you have a food allergy or intolerance, or would like more information about our ingredients, please ask a member of our team."]},

    # ---------------------------------------------------------------- DRINKS
    {"id": "cocktails", "group": "drinks", "eyebrow": "From the bar", "title": "Cocktails", "short": "Cocktails",
     "pdf": "The-Pheonix_Wine-List_140x297mm-8pp-1.pdf",
     "sections": [
        {"title": "Cocktails", "items": [
            {"n": "Margarita (Classic / Spicy)", "p": "8.95 / 9.95", "d": "tequila, liqueurs, agave syrup &amp; fresh lime with salt / sugar rim"},
            {"n": "Mojito (Classic / Raspberry)", "p": "9.25 / 9.75", "d": "havana rum, mint, lime, dark sugar, soda"},
            {"n": "Daiquiri (Classic / Strawberry)", "p": "8.95 / 9.95", "d": "havana rum, fresh mint, fruit puree, lime juice &amp; sweet syrup"},
            {"n": "Negroni (Classic / Whiskey)", "p": "10.25 / 11.25", "d": "bitter-sweet and orange flavours stirred with campari / whiskey, campari, sweet vermouth &amp; orange twist"},
            {"n": "Mule (Classic / Passionfruit)", "p": "9.25 / 9.75", "d": "absolut vodka, ginger beer and lime juice or passion fruit, garnished with a sprig of mint"},
            {"n": "Sour (Whiskey / Amaretto)", "p": "10.50", "d": "bulleit bourbon or amaretto, lemon juice, angostura bitters, sugar syrup"},
            {"n": "Pimm&rsquo;s No 1", "p": "8.25", "d": "lemonade, crushed ice, summer fruits &amp; mint sprig"},
        ]},
        {"title": "Spritz", "items": [
            {"n": "Aperol Spritz", "p": "9.00", "d": "prosecco, aperol, soda"},
            {"n": "Hugo Spritz", "p": "9.50", "d": "prosecco, elderflower with a splash of sparkling water &amp; fresh mint"},
            {"n": "Limoncello Spritz", "p": "9.25", "d": "limoncello, prosecco, strawberry &amp; soda water"},
            {"n": "Paloma Spritz", "p": "9.50", "d": "silver tequila topped with pink grapefruit soda, fresh lime &amp; grapefruit"},
        ]},
        {"title": "Sparkling", "items": [
            {"n": "Kir Royale", "p": "8.75", "d": "cr&egrave;me de cassis &amp; prosecco"},
            {"n": "Mimosa", "p": "10.50", "d": "champagne, orange juice"},
            {"n": "Strawberry &amp; Raspberry Bellini", "p": "10.50", "d": "prosecco, chambord, strawberry puree"},
        ]},
        {"title": "Martinis", "items": [
            {"n": "Espresso", "p": "9.75", "d": "smirnoff vodka, blended with coffee &amp; chocolate bitters"},
            {"n": "Pornstar", "p": "9.95", "d": "smirnoff vodka with passion fruit liqueurs &amp; prosecco"},
        ]},
        {"title": "Mocktails", "items": [
            {"n": "Passionfruit &amp; Elderflower Spritz", "p": "7.50", "d": "passionfruit puree, elderflower syrup, mint, sour mix &amp; lemonade"},
            {"n": "Berry Lime Burst", "p": "7.50", "d": "raspberry puree, cranberry juice, fresh lime &amp; soda"},
        ]},
     ]},

    {"id": "wine", "group": "drinks", "eyebrow": "By the bottle &amp; glass", "title": "Wine List", "short": "Wine",
     "pdf": "The-Pheonix_Wine-List_140x297mm-8pp-1.pdf",
     "fww": True,  # Fine Wine Wednesdays box at the top; wines marked "fww": 1 get the bottle
     "sections": [
        {"title": "Sparkling", "note": "Bottle &middot; 125ml", "items": [
            {"n": "Pirani Prosecco", "fww": 1, "t": "Veneto, Italy", "p": "&pound;30.00", "g": "125ml &pound;7.40", "d": "Crisp, fresh and easy-drinking with pear, apple and gentle citrus."},
            {"n": "Pirani Prosecco Ros&eacute;", "fww": 1, "t": "Veneto, Italy", "p": "&pound;32.00", "d": "Fresh summer berries, delicate florals and a lively finish."},
            {"n": "Cr&eacute;mant de Bourgogne Blanc de Blanc, Maison Jaffelin", "t": "Burgundy, France", "p": "&pound;45.00", "d": "Elegant and creamy with citrus, orchard fruit and fine bubbles."},
            {"n": "Nyetimber Classic Cuv&eacute;e", "t": "Sussex, England", "p": "&pound;65.00", "d": "Beautifully balanced with citrus, brioche and impressive finesse."},
            {"n": "Laurent-Perrier La Cuv&eacute;e", "t": "Champagne, France", "p": "&pound;85.00", "d": "Fresh, elegant Champagne with citrus, white flowers and subtle richness."},
        ]},
        {"title": "Ros&eacute;", "note": "Bottle &middot; 125ml &middot; 175ml &middot; 250ml", "items": [
            {"n": "Pinot Grigio Ros&eacute;, Corte Vista", "fww": 1, "t": "Veneto, Italy", "p": "&pound;30.00", "g": "125ml &pound;6.00 &middot; 175ml &pound;7.30 &middot; 250ml &pound;10.00", "d": "Light and refreshing with strawberry fruit and a crisp finish."},
            {"n": "C&ocirc;tes de Provence, Boulevard (Organic)", "t": "Provence, France", "p": "&pound;40.00", "d": "Delicate and dry with wild strawberry, peach and citrus notes."},
        ]},
        {"title": "White", "note": "Bottle &middot; 125ml &middot; 175ml &middot; 250ml", "items": [
            {"n": "Pinot Grigio, Corte Vista", "fww": 1, "t": "Veneto, Italy", "p": "&pound;30.00", "g": "125ml &pound;6.00 &middot; 175ml &pound;7.30 &middot; 250ml &pound;10.00", "d": "Clean, crisp and refreshing with pear and citrus character."},
            {"n": "Chenin Blanc, Writer&rsquo;s Block", "t": "Western Cape, South Africa", "p": "&pound;30.00", "g": "125ml &pound;6.00 &middot; 175ml &pound;7.30 &middot; 250ml &pound;10.00", "d": "Ripe peach and melon balanced by bright freshness."},
            {"n": "Chardonnay, Tempus Two Silver Series", "fww": 1, "t": "Australia", "p": "&pound;35.00", "g": "125ml &pound;6.50 &middot; 175ml &pound;7.50 &middot; 250ml &pound;10.80", "d": "Smooth and rounded with ripe stone fruit and a touch of creaminess."},
            {"n": "Sauvignon Blanc, Turtle Bay", "t": "Marlborough, New Zealand", "p": "&pound;37.50", "g": "125ml &pound;6.70 &middot; 175ml &pound;8.90 &middot; 250ml &pound;12.50", "d": "Classic Marlborough Sauvignon, bursting with gooseberry and passionfruit."},
            {"n": "Gavi di Gavi, La Soraia", "t": "Piedmont, Italy", "p": "&pound;42.00", "g": "125ml &pound;7.00 &middot; 175ml &pound;10.40 &middot; 250ml &pound;14.00", "d": "Elegant and refined with citrus, white blossom and a mineral finish."},
            {"n": "Vinho Verde, Janelas Antigas", "t": "Vinho Verde, Portugal", "p": "&pound;32.00", "d": "Zesty, vibrant and wonderfully easy to enjoy."},
            {"n": "Picpoul de Pinet, Les Roches Sainte", "t": "Languedoc, France", "p": "&pound;40.00", "d": "Crisp and refreshing with citrus and coastal minerality."},
            {"n": "Viognier, Domaine de La Baume", "t": "Languedoc, France", "p": "&pound;40.00", "d": "Soft and aromatic with peach, apricot and floral notes."},
            {"n": "Albari&ntilde;o, Entreflores", "fww": 1, "t": "Rias Baixas, Spain", "p": "&pound;44.00", "d": "Fresh stone fruit and citrus with plenty of character."},
            {"n": "Chablis, Domaine Dupr&eacute;", "fww": 1, "t": "Burgundy, France", "p": "&pound;55.00", "d": "Classic Chablis with citrus, green apple and minerality."},
            {"n": "Sancerre, Domaine Planchon-Raffatin", "t": "Loire, France", "p": "&pound;60.00", "d": "Fresh, vibrant and beautifully balanced with citrus and flinty notes."},
        ]},
        {"title": "Red", "note": "Bottle &middot; 125ml &middot; 175ml &middot; 250ml", "items": [
            {"n": "Merlot, El Dueto", "fww": 1, "t": "Chile", "p": "&pound;29.50", "g": "125ml &pound;5.90 &middot; 175ml &pound;7.20 &middot; 250ml &pound;10.00", "d": "Soft and approachable with ripe plum and blackberry fruit."},
            {"n": "Shiraz, Writer&rsquo;s Block", "t": "Australia", "p": "&pound;30.00", "g": "125ml &pound;6.00 &middot; 175ml &pound;7.30 &middot; 250ml &pound;10.20", "d": "Rich dark fruit and black pepper spice with plenty of flavour."},
            {"n": "Rioja Tempranillo, Carlos Serres (Organic)", "fww": 1, "t": "Rioja, Spain", "p": "&pound;32.00", "g": "125ml &pound;6.30 &middot; 175ml &pound;7.50 &middot; 250ml &pound;10.80", "d": "Ripe red fruit, gentle oak and smooth vanilla spice."},
            {"n": "Pinot Noir, Baron Philippe de Rothschild", "t": "Languedoc, France", "p": "&pound;35.00", "g": "125ml &pound;6.50 &middot; 175ml &pound;8.50 &middot; 250ml &pound;11.70", "d": "Silky and elegant with bright red berry fruit."},
            {"n": "Primitivo ERA (Organic)", "t": "Salento, Italy", "p": "&pound;35.00", "g": "125ml &pound;6.50 &middot; 175ml &pound;8.50 &middot; 250ml &pound;11.70", "d": "Rich dark berry fruit with soft spice and a smooth finish."},
            {"n": "Malbec Bonarda, Healy &amp; Gray", "fww": 1, "t": "Mendoza, Argentina", "p": "&pound;37.50", "g": "125ml &pound;6.70 &middot; 175ml &pound;8.90 &middot; 250ml &pound;12.50", "d": "Rich blackberry and plum with a smooth finish."},
            {"n": "C&ocirc;tes du Rh&ocirc;ne, La Grand Comtadine", "t": "Rh&ocirc;ne, France", "p": "&pound;42.00", "g": "125ml &pound;7.00 &middot; 175ml &pound;10.40 &middot; 250ml &pound;14.00", "d": "Dark berry fruit, pepper spice and classic Rh&ocirc;ne character."},
            {"n": "Reserva Rioja, Marqu&eacute;s de Atrio", "t": "Spain", "p": "&pound;45.00", "d": "Mature fruit flavours with gentle oak and warming spice."},
            {"n": "Saint-&Eacute;milion Grand Cru, Vielle Tour Larose", "t": "Bordeaux, France", "p": "&pound;50.00", "d": "Classic Bordeaux with black fruit, cedar and fine structure."},
            {"n": "Ch&acirc;teauneuf-du-Pape, Ch&acirc;teau Beauc&egrave;ne", "fww": 1, "t": "France", "p": "&pound;60.00", "d": "Powerful yet elegant with dark fruits, herbs and spice."},
            {"n": "Amarone Monteci (Organic)", "t": "Veneto, Italy", "p": "&pound;75.00", "d": "Concentrated dark fruit, spice and exceptional richness."},
        ]},
        {"title": "Sweet", "note": "Bottle &middot; 50ml", "items": [
            {"n": "Maison Sichel Sauternes (37.5cl)", "p": "&pound;25.00", "g": "50ml &pound;5.50"},
        ]},
     ]},

    {"id": "gin", "group": "drinks", "eyebrow": "Sips of the season", "title": "Gin &amp; Tonic", "short": "Gin &amp; tonic",
     "pdf": "The-Phoenix-Inn-FT1276-2.pdf",
     "intro": "We pair all of our spirits with Fever-Tree Premium Mixers. All spirits are served as a 25ml measure; if you&rsquo;d like a 50ml measure, just ask when you order. We also have a selection of world gins: ask your bartender for more advice.",
     "sections": [
        {"title": "Gin &amp; tonic", "note": "Prices are single / double", "items": [
            {"n": "Beefeater Blood Orange", "t": "South London", "p": "&pound;5.25 / &pound;9.25", "d": "A bittersweet, juicy flavour and a vibrant, striking orange colour.", "x": "Paired with Fever-Tree Mediterranean Tonic"},
            {"n": "Beefeater Pink", "t": "South London", "p": "&pound;5.25 / &pound;9.25", "d": "A twist on the classic Beefeater gin with fresh, fruity strawberry notes.", "x": "Paired with Fever-Tree Refreshingly Light Indian Tonic"},
            {"n": "Bombay Bramble", "t": "Hampshire", "p": "&pound;5.65 / &pound;9.00", "d": "Bursting with natural flavours of blackberries and raspberries, alongside vibrant juniper and star anise.", "x": "Paired with Fever-Tree Indian Tonic"},
            {"n": "Bombay Sapphire", "t": "Hampshire", "p": "&pound;5.65 / &pound;9.00", "d": "Aromatic, balanced, bright citrus and warming spice from ten botanicals from around the world.", "x": "Paired with Fever-Tree Mediterranean Tonic"},
            {"n": "Chase Pink Grapefruit &amp; Pomelo", "t": "Herefordshire", "p": "&pound;6.75 / &pound;11.25", "d": "Sweet and citric with a bitter almond finish.", "x": "Paired with Fever-Tree Mediterranean Tonic"},
            {"n": "Hendrick&rsquo;s", "t": "South Ayrshire", "p": "&pound;6.35 / &pound;10.65", "d": "Delightfully infused with cucumber and rose petal.", "x": "Paired with Fever-Tree Elderflower Tonic"},
            {"n": "Malfy Con Arancia", "t": "Torino, Italy", "p": "&pound;6.75 / &pound;11.25", "d": "Sicilian blood oranges, Italian juniper and five more traditional botanicals give a zesty citrus flavour.", "x": "Paired with Fever-Tree Mediterranean Tonic"},
            {"n": "Silent Pool", "t": "Surrey", "p": "&pound;6.60 / &pound;11.10", "d": "Rich, clean juniper-led spirit with floral layers of lavender and chamomile.", "x": "Paired with Fever-Tree Elderflower Tonic"},
            {"n": "Sipsmith London Dry", "t": "West London", "p": "&pound;5.75 / &pound;10.00", "d": "Exceptionally well balanced with a classic juniper front.", "x": "Paired with Fever-Tree Indian Tonic"},
            {"n": "Tanqueray No. Ten", "t": "Edinburgh", "p": "&pound;7.75 / &pound;12.50", "d": "Named after the &ldquo;Tiny Ten&rdquo; still: camomile flowers and fresh citrus are added to the original Tanqueray recipe.", "x": "Paired with Fever-Tree Mediterranean Tonic"},
            {"n": "Warner&rsquo;s Rhubarb", "t": "Northamptonshire", "p": "&pound;6.50 / &pound;11.00", "d": "A big hit of rhubarb, soft citrus, pecans and caramel. Could easily be a sipping gin served ice cold.", "x": "Paired with Fever-Tree Indian Tonic"},
        ]},
     ]},

    # ---------------------------------------------------------------- CHRISTMAS
    {"id": "festive", "group": "xmas", "eyebrow": "19 Nov &ndash; 23 Dec", "title": "Festive Menu", "short": "Festive", "badge": "Christmas 2026",
     "pdf": "PHOENIX-XMAS-DAY-26-2-1.pdf",
     "intro": "<b>2 courses &pound;34 &middot; 3 courses &pound;40.</b> Available from 19th November to 23rd December 2026, excluding Sundays. "
              "A &pound;10 per person non-refundable deposit is required to confirm all reservations. A full refund will be issued for any cancellation two weeks before the date of the reservation.",
     "sections": [
        {"title": "Starter", "items": [
            {"n": "Classic Freshwater Prawn Cocktail", "t": "GFO", "d": "Succulent prawns, Marie Rose &amp; crunchy baby gem"},
            {"n": "Smooth Duck Liver Parfait", "t": "GFO", "d": "Spiced plum comp&ocirc;te, pickled walnuts &amp; toasted brioche"},
            {"n": "Roasted Parsnip &amp; Sage Soup", "t": "VE, GFO", "d": "Curried oil, crispy onions &amp; toasted focaccia"},
            {"n": "Hot Smoked Salmon P&acirc;t&eacute;", "t": "GFO", "d": "Pickled cucumber, horseradish cream cheese, capers &amp; crusty bread"},
            {"n": "Korean Fried Cauliflower", "t": "V", "d": "Sweet &amp; spicy gochujang sauce, spring onion &amp; chilli"},
        ]},
        {"title": "Mains", "items": [
            {"n": "Roast Breast of Turkey", "t": "GFO", "d": "Honey glazed parsnips, sage &amp; chestnut stuffing, traditional trimmings &amp; cranberry sauce"},
            {"n": "Chestnut Mushroom &amp; Spinach Risotto", "t": "GF, VEO", "d": "Delicious risotto, toasted sunflower seeds, fragrant garlic &amp; chilli oil"},
            {"n": "Braised Beef Shin, Horseradish &amp; Jerusalem Artichoke", "t": "GF", "d": "Slow-cooked beef shin, buttery horseradish mash, crisp Jerusalem artichokes, garlic spinach &amp; rich red wine gravy"},
            {"n": "Roasted Pav&eacute; of Salmon", "t": "GF", "d": "Warm lentil &amp; chorizo stew, baby spinach &amp; buttered tenderstem broccoli"},
            {"n": "Roasted Cornish Cod Loin", "t": "GF", "d": "Saffron seafood chowder, braised fennel &amp; preserved lemon"},
        ]},
        {"title": "Dessert", "items": [
            {"n": "Black Forest Chocolate Brownie", "t": "GF", "d": "Warm chocolate sauce, vanilla bean ice cream, cherry comp&ocirc;te &amp; golden honeycomb"},
            {"n": "Spiced Pear &amp; Braeburn Apple Crumble", "t": "VE, GF", "d": "Vanilla ice cream or warm custard"},
            {"n": "Proper Boozy Xmas Pudding", "t": "GFO", "d": "Classic brandy butter sauce &amp; redcurrants"},
            {"n": "Pistachio &amp; Lemon Curd Pavlova", "t": "V, GF", "d": "Whipped citrus lemon curd &amp; pistachio drizzle"},
            {"n": "Artisan Festive Cheese", "t": "GFO", "p": "+&pound;3.00", "d": "Sourdough crackers, mulled wine-spiced fig chutney, grapes &amp; walnuts"},
        ]},
        {"title": "Festive drinks", "note": "&pound;10 each", "cols": True, "items": [
            {"n": "Buck&rsquo;s Fizz", "d": "Champagne, orange juice &amp; zesty peel"},
            {"n": "Amaretto Spritz", "d": "Orange juice, amaretto"},
            {"n": "Blood Orange Spritz", "d": "Blood orange gin, Aperol, prosecco &amp; soda"},
            {"n": "Salted Caramel Espresso Martini", "d": "Tequila, salted caramel, Tia Maria &amp; espresso"},
        ]},
     ], "footer": FESTIVE_FOOTER},

    {"id": "xmasday", "group": "xmas", "eyebrow": "25 December 2026", "title": "Christmas Day", "short": "Christmas Day", "badge": "Christmas 2026",
     "pdf": "PHOENIX-XMAS-DAY-26-2-1.pdf",
     "intro": "<b>Adult &pound;130 &middot; Child &pound;60 (under 10).</b> A complimentary glass of Champagne on arrival, or juice for children.",
     "sections": [
        {"title": "Starter", "items": XMAS_STARTERS},
        {"title": "Mains", "items": [{"n": "&ldquo;Traditional Three-Bird Christmas Roast&rdquo;", "t": "GFO", "d": "Honey glazed parsnips, sage &amp; chestnut stuffing, traditional trimmings &amp; cranberry sauce"}] + XMAS_MAINS_REST},
        {"title": "Dessert", "items": XMAS_DESSERTS},
        WRAP_UP, KIDS_XMAS,
     ], "footer": FESTIVE_FOOTER},

    {"id": "boxing", "group": "xmas", "eyebrow": "26 December 2026", "title": "Boxing Day", "short": "Boxing Day", "badge": "Christmas 2026",
     "pdf": "PHOENIX-BOXING-DAY-26-2-1.pdf",
     "intro": "<b>Adult &pound;65 &middot; Child &pound;25 (under 10).</b> A complimentary glass of Champagne on arrival, or juice for children.",
     "sections": [
        {"title": "Starter", "items": XMAS_STARTERS},
        {"title": "Mains", "items": [{"n": "Roast Breast of Turkey", "t": "GFO", "d": "Honey glazed parsnips, sage &amp; chestnut stuffing, traditional trimmings &amp; cranberry sauce"}] + XMAS_MAINS_REST},
        {"title": "Dessert", "items": XMAS_DESSERTS},
        WRAP_UP, KIDS_XMAS,
     ], "footer": FESTIVE_FOOTER},
]
