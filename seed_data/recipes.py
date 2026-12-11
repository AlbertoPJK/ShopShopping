"""
The 30 recipes for the seed data.

Every ingredient is (measurement, product name, packages to buy):
  - measurement   what the cook uses, shown on the recipe page ("3 cloves")
  - product name   must match a name in products.csv exactly
  - packages      how many of that product to buy; it drives the price
                  (products sold "per lb" use pounds, e.g. 1.5)
"""

RECIPES = [
    {
        "name": "Smoky Chipotle Chicken Tinga Tacos",
        "description": "Tender chicken thighs simmered in a smoky chipotle-tomato sauce until they "
                       "fall apart, piled onto warm corn tortillas and finished with salty cotija, "
                       "crisp white onion and a bright squeeze of lime.",
        "ingredients": [
            ("1 1/2 lb", "Boneless Skinless Chicken Thighs (per lb)", 1.5),
            ("3 peppers + 2 tbsp sauce", "Chipotle Peppers in Adobo (7 oz)", 1),
            ("1 can", "Fire-Roasted Diced Tomatoes (14.5 oz)", 1),
            ("1", "White Onion", 1),
            ("3 cloves", "Garlic Bulb", 1),
            ("1 tsp", "Mexican Oregano (0.75 oz)", 1),
            ("12", "Corn Tortillas (30 ct)", 1),
            ("1/2 cup crumbled", "Cotija Cheese (10 oz)", 1),
            ("1/2 cup chopped", "Fresh Cilantro (Bunch)", 1),
            ("2", "Lime", 2),
        ],
        "steps": [
            "Simmer the chicken in salted water for 20 minutes, then shred it with two forks.",
            "Saute half the onion and the garlic until soft, then add the tomatoes, chipotles and oregano.",
            "Blend the sauce smooth, return it to the pan and fold in the chicken. Simmer 10 minutes.",
            "Warm the tortillas in a dry skillet and fill them with the tinga.",
            "Top with cotija, the remaining onion, cilantro and lime wedges.",
        ],
    },
    {
        "name": "Tuscan Butter Salmon",
        "description": "Pan-seared salmon with a golden, crackling crust, bathed in a velvety garlic "
                       "cream sauce studded with sun-dried tomatoes, wilted spinach and nutty "
                       "parmesan. Rich, silky and made for mopping up with crusty bread.",
        "ingredients": [
            ("1 1/2 lb (4 fillets)", "Atlantic Salmon Fillet (per lb)", 1.5),
            ("3 tbsp", "Unsalted Butter (1 lb)", 1),
            ("4 cloves", "Garlic Bulb", 1),
            ("1/2 cup chopped", "Sun-Dried Tomatoes (8.5 oz)", 1),
            ("3 cups", "Baby Spinach (5 oz)", 1),
            ("3/4 cup", "Heavy Whipping Cream (Pint)", 1),
            ("1/2 cup", "Grated Parmesan (8 oz)", 1),
            ("1 tsp", "Italian Seasoning (0.75 oz)", 1),
            ("1 loaf", "French Baguette", 1),
        ],
        "steps": [
            "Season the salmon and sear it skin-side up in 1 tbsp butter for 4 minutes per side. Set aside.",
            "Melt the remaining butter, add the garlic and sun-dried tomatoes and cook for 1 minute.",
            "Pour in the cream, Italian seasoning and parmesan and simmer until slightly thickened.",
            "Stir in the spinach until wilted, then nestle the salmon back into the sauce.",
            "Spoon the sauce over the fish and serve with sliced baguette.",
        ],
    },
    {
        "name": "Silky Roman Carbonara",
        "description": "Spaghetti tossed in a glossy sauce of egg yolks and sharp pecorino, laced "
                       "with crisp, rendered guanciale and a generous crack of black pepper. "
                       "Impossibly creamy without a single drop of cream.",
        "ingredients": [
            ("1 lb", "Spaghetti (1 lb)", 1),
            ("6 oz, cut in strips", "Guanciale (8 oz)", 1),
            ("4 yolks + 1 whole egg", "Large Eggs", 1),
            ("1 cup finely grated", "Pecorino Romano (8 oz)", 1),
            ("2 tsp freshly cracked", "Black Peppercorns (4 oz)", 1),
        ],
        "steps": [
            "Cook the guanciale slowly in a dry pan until crisp and the fat has rendered.",
            "Whisk the yolks, whole egg, pecorino and most of the pepper into a thick paste.",
            "Boil the spaghetti in lightly salted water until al dente. Save 1 cup of pasta water.",
            "Off the heat, toss the pasta with the guanciale and its fat, then the egg mixture.",
            "Add splashes of pasta water, tossing constantly, until glossy. Finish with more pepper.",
        ],
    },
    {
        "name": "Gochujang-Glazed Pork Belly Rice Bowls",
        "description": "Thick slabs of pork belly roasted until crackling at the edges, lacquered in "
                       "a sweet-and-fiery gochujang glaze and served over steamed jasmine rice with "
                       "tangy kimchi, cool cucumber and a shower of sesame and scallions.",
        "ingredients": [
            ("1 1/2 lb", "Pork Belly (per lb)", 1.5),
            ("3 tbsp", "Gochujang (17.6 oz)", 1),
            ("2 tbsp", "Honey (12 oz)", 1),
            ("1 tbsp", "Soy Sauce (15 oz)", 1),
            ("1 tsp", "Toasted Sesame Oil (5 oz)", 1),
            ("2 cloves", "Garlic Bulb", 1),
            ("2 cups", "Jasmine Rice (2 lb)", 1),
            ("1 cup", "Kimchi (16 oz)", 1),
            ("1, thinly sliced", "English Cucumber", 1),
            ("3", "Green Onions (Bunch)", 1),
            ("1 tbsp", "Toasted Sesame Seeds (2 oz)", 1),
        ],
        "steps": [
            "Slice the pork belly 1/2 inch thick and roast at 425F for 25 minutes until crisp.",
            "Whisk the gochujang, honey, soy sauce, sesame oil and grated garlic into a glaze.",
            "Brush the glaze over the pork and roast 8 more minutes until sticky and caramelized.",
            "Meanwhile, cook the jasmine rice.",
            "Build bowls of rice, pork, kimchi and cucumber. Top with scallions and sesame seeds.",
        ],
    },
    {
        "name": "Thai Green Curry with Chicken and Thai Basil",
        "description": "A fragrant, coconut-rich green curry humming with lemongrass and fresh chili, "
                       "simmered with tender chicken, eggplant and bamboo shoots, then finished with "
                       "a fistful of Thai basil and spooned over jasmine rice.",
        "ingredients": [
            ("1 1/2 lb", "Boneless Skinless Chicken Breasts (per lb)", 1.5),
            ("3 tbsp", "Thai Green Curry Paste (4 oz)", 1),
            ("2 cans", "Coconut Milk (13.5 oz)", 2),
            ("1 can, drained", "Bamboo Shoots (8 oz)", 1),
            ("1, sliced", "Red Bell Pepper", 1),
            ("1, cubed", "Japanese Eggplant", 1),
            ("4 leaves", "Makrut Lime Leaves (0.5 oz)", 1),
            ("2 tbsp", "Fish Sauce (6.76 oz)", 1),
            ("1 tbsp", "Palm Sugar (8 oz)", 1),
            ("1 cup leaves", "Thai Basil (Bunch)", 1),
            ("2 cups", "Jasmine Rice (2 lb)", 1),
        ],
        "steps": [
            "Fry the curry paste in a few spoonfuls of the thick coconut cream until fragrant.",
            "Add the sliced chicken and stir until coated and no longer pink on the outside.",
            "Pour in the rest of the coconut milk with the lime leaves, eggplant and bamboo shoots.",
            "Simmer 12 minutes, add the bell pepper, then season with fish sauce and palm sugar.",
            "Stir in the Thai basil off the heat and serve over jasmine rice.",
        ],
    },
    {
        "name": "Red Wine Braised Short Ribs over Parmesan Polenta",
        "description": "Beef short ribs braised low and slow in red wine, garlic and thyme until they "
                       "slip off the bone, then spooned with their glossy, deeply savory sauce over a "
                       "bed of buttery, parmesan-rich polenta.",
        "ingredients": [
            ("3 lb", "Beef Short Ribs (per lb)", 3),
            ("1 bottle", "Dry Red Wine (750 ml)", 1),
            ("2 cups", "Beef Broth (32 oz)", 1),
            ("1, diced", "Yellow Onion", 1),
            ("2, diced", "Carrots (2 lb Bag)", 1),
            ("2 stalks, diced", "Celery", 1),
            ("6 cloves", "Garlic Bulb", 1),
            ("2 tbsp", "Tomato Paste (6 oz)", 1),
            ("4 sprigs", "Fresh Thyme (0.75 oz)", 1),
            ("1 cup", "Polenta (1 lb)", 1),
            ("1/2 cup", "Grated Parmesan (8 oz)", 1),
            ("3 tbsp", "Unsalted Butter (1 lb)", 1),
        ],
        "steps": [
            "Season and brown the short ribs on all sides in a heavy pot. Set aside.",
            "Soften the onion, carrot, celery and garlic, then stir in the tomato paste.",
            "Add the wine, broth and thyme, return the ribs and braise covered at 325F for 3 hours.",
            "Whisk the polenta into 4 cups of simmering water and cook 30 minutes, stirring often.",
            "Finish the polenta with butter and parmesan. Serve the ribs and reduced sauce on top.",
        ],
    },
    {
        "name": "Lemon-Garlic Shrimp Scampi Linguine",
        "description": "Plump shrimp sizzled in butter with an indecent amount of garlic, a splash of "
                       "white wine and a pinch of chili, tossed with silky linguine, bright lemon and "
                       "a handful of fresh parsley.",
        "ingredients": [
            ("1 lb, peeled", "Large Shrimp (per lb)", 1),
            ("1 lb", "Linguine (1 lb)", 1),
            ("6 cloves", "Garlic Bulb", 1),
            ("4 tbsp", "Unsalted Butter (1 lb)", 1),
            ("2 tbsp", "Extra Virgin Olive Oil (500 ml)", 1),
            ("1/2 cup", "Dry White Wine (750 ml)", 1),
            ("1/2 tsp", "Red Pepper Flakes (1.5 oz)", 1),
            ("1, zested and juiced", "Lemon", 1),
            ("1/2 cup chopped", "Fresh Flat-Leaf Parsley (Bunch)", 1),
        ],
        "steps": [
            "Boil the linguine until al dente. Save 1/2 cup of pasta water.",
            "Sear the shrimp in olive oil for 1 minute per side and move them to a plate.",
            "Melt the butter, add the garlic and chili flakes and cook until fragrant.",
            "Add the wine and reduce by half, then add the lemon juice and zest.",
            "Toss in the pasta, shrimp, parsley and a splash of pasta water until glossy.",
        ],
    },
    {
        "name": "Creamy Wild Mushroom Risotto",
        "description": "Arborio rice coaxed slowly into a creamy risotto with earthy cremini, shiitake "
                       "and porcini, deglazed with white wine and finished with butter, "
                       "Parmigiano-Reggiano and fresh thyme. Deep, woodsy and deeply comforting.",
        "ingredients": [
            ("1 1/2 cups", "Arborio Rice (1 lb)", 1),
            ("8 oz, sliced", "Cremini Mushrooms (8 oz)", 1),
            ("3.5 oz, sliced", "Shiitake Mushrooms (3.5 oz)", 1),
            ("1/2 oz, soaked", "Dried Porcini Mushrooms (1 oz)", 1),
            ("2, minced", "Shallots (8 oz)", 1),
            ("6 cups", "Vegetable Broth (32 oz)", 2),
            ("1/2 cup", "Dry White Wine (750 ml)", 1),
            ("3/4 cup grated", "Parmigiano-Reggiano (8 oz)", 1),
            ("3 tbsp", "Unsalted Butter (1 lb)", 1),
            ("2 tsp leaves", "Fresh Thyme (0.75 oz)", 1),
        ],
        "steps": [
            "Soak the porcini in 1 cup hot water, then chop them and add the liquid to the broth.",
            "Brown the fresh mushrooms in 1 tbsp butter and set aside.",
            "Soften the shallots in another tbsp butter, add the rice and toast for 2 minutes.",
            "Add the wine, then the warm broth one ladle at a time, stirring until each is absorbed.",
            "After about 20 minutes, fold in the mushrooms, thyme, parmesan and the last of the butter.",
        ],
    },
    {
        "name": "Chicken Tikka Masala with Garlic Naan",
        "description": "Charred, yogurt-marinated chicken simmered in a velvety tomato-cream sauce "
                       "perfumed with garam masala, ginger and garlic. Warm, gently spiced and "
                       "begging to be scooped up with pillowy naan and fluffy basmati.",
        "ingredients": [
            ("2 lb, cubed", "Boneless Skinless Chicken Thighs (per lb)", 2),
            ("1 cup", "Plain Greek Yogurt (32 oz)", 1),
            ("2 tbsp", "Garam Masala (2 oz)", 1),
            ("2 tsp", "Ground Cumin (2 oz)", 1),
            ("1 tsp", "Ground Turmeric (2 oz)", 1),
            ("2 tbsp grated", "Fresh Ginger Root (per lb)", 0.25),
            ("5 cloves", "Garlic Bulb", 1),
            ("1, diced", "Yellow Onion", 1),
            ("1 can", "Crushed Tomatoes (28 oz)", 1),
            ("3/4 cup", "Heavy Whipping Cream (Pint)", 1),
            ("2 tbsp", "Ghee (13 oz)", 1),
            ("1 1/2 cups", "Basmati Rice (2 lb)", 1),
            ("4 pieces", "Naan (2 ct)", 2),
            ("1/4 cup chopped", "Fresh Cilantro (Bunch)", 1),
        ],
        "steps": [
            "Marinate the chicken in yogurt, half the spices, ginger and garlic for at least 1 hour.",
            "Broil the chicken until charred at the edges, about 10 minutes.",
            "Cook the onion in ghee until golden, add the remaining spices, ginger and garlic.",
            "Add the tomatoes and simmer 15 minutes, then stir in the cream and chicken.",
            "Serve over basmati with warm naan brushed with ghee and topped with cilantro.",
        ],
    },
    {
        "name": "Crispy-Edged Double Smash Burgers",
        "description": "Two thin beef patties smashed onto a screaming-hot griddle until lacy and "
                       "caramelized, layered with melting American cheese, tangy pickles and a "
                       "creamy house sauce on a soft, toasted brioche bun.",
        "ingredients": [
            ("1 1/2 lb", "Ground Beef 80/20 (1 lb)", 2),
            ("4", "Brioche Burger Buns (4 ct)", 1),
            ("8 slices", "American Cheese Singles (16 ct)", 1),
            ("1/2 cup sliced", "Dill Pickle Spears (24 oz)", 1),
            ("1, thinly sliced", "Sweet Onion", 1),
            ("4 leaves", "Head of Lettuce", 1),
            ("1/4 cup", "Mayonnaise", 1),
            ("2 tbsp", "Ketchup", 1),
            ("1 tbsp", "Yellow Mustard (14 oz)", 1),
        ],
        "steps": [
            "Stir the mayonnaise, ketchup, mustard and a little chopped pickle into a house sauce.",
            "Roll the beef into eight loose 3 oz balls and heat a cast-iron pan until smoking.",
            "Smash each ball flat with a spatula, season, and cook 2 minutes until deeply browned.",
            "Flip, add a slice of cheese, and stack two patties together.",
            "Toast the buns and build: sauce, lettuce, patties, onion and pickles.",
        ],
    },
    {
        "name": "Baja Fish Tacos with Mango Salsa",
        "description": "Golden mahi mahi dusted in chili-lime spice, tucked into warm tortillas with "
                       "crunchy cabbage slaw, sweet-and-spicy mango salsa and a cool drizzle of "
                       "lime crema. Sunshine on a plate.",
        "ingredients": [
            ("1 1/2 lb", "Mahi Mahi Fillet (per lb)", 1.5),
            ("1 tbsp", "Chili Lime Seasoning (2.5 oz)", 1),
            ("12", "Corn Tortillas (30 ct)", 1),
            ("3 cups", "Coleslaw Mix (14 oz)", 1),
            ("1, diced", "Mango", 1),
            ("1/2, diced", "Red Onion", 1),
            ("1, minced", "Jalapeno Peppers (per lb)", 0.25),
            ("3", "Lime", 3),
            ("1/2 cup", "Crema Mexicana (15 oz)", 1),
            ("1, sliced", "Avocado", 1),
            ("1/4 cup chopped", "Fresh Cilantro (Bunch)", 1),
        ],
        "steps": [
            "Mix the mango, red onion, jalapeno, cilantro and the juice of 1 lime into a salsa.",
            "Stir the crema with the juice of 1 lime and toss half of it with the slaw.",
            "Season the fish with chili-lime seasoning and sear 3 minutes per side, then flake it.",
            "Warm the tortillas and fill them with slaw, fish, mango salsa and avocado.",
            "Drizzle with the remaining lime crema and serve with lime wedges.",
        ],
    },
    {
        "name": "Ginger Beef and Broccoli",
        "description": "Thinly sliced flank steak seared in a smoking-hot wok and tossed with "
                       "crisp-tender broccoli in a glossy, garlicky oyster-soy sauce with fresh "
                       "ginger. Takeout-style, only better, over fluffy white rice.",
        "ingredients": [
            ("1 1/2 lb, thinly sliced", "Flank Steak (per lb)", 1.5),
            ("2 crowns, in florets", "Broccoli Crown", 2),
            ("3 tbsp", "Oyster Sauce (9 oz)", 1),
            ("3 tbsp", "Soy Sauce (15 oz)", 1),
            ("1 tbsp", "Light Brown Sugar (2 lb)", 1),
            ("1 tbsp", "Cornstarch (16 oz)", 1),
            ("1 tbsp grated", "Fresh Ginger Root (per lb)", 0.25),
            ("4 cloves", "Garlic Bulb", 1),
            ("2 tbsp", "Peanut Oil (24 oz)", 1),
            ("2 cups", "Long Grain White Rice (2 lb)", 1),
        ],
        "steps": [
            "Toss the beef with 1 tbsp soy sauce and the cornstarch.",
            "Whisk the oyster sauce, remaining soy sauce, brown sugar and 1/3 cup water.",
            "Sear the beef in batches in a very hot wok with peanut oil and set aside.",
            "Stir-fry the broccoli with the ginger and garlic, adding a splash of water to steam it.",
            "Return the beef, add the sauce and toss until glossy. Serve over rice.",
        ],
    },
    {
        "name": "Sheet-Pan Greek Lemon Chicken and Potatoes",
        "description": "Bone-in chicken thighs and potato wedges roasted together in lemon, garlic "
                       "and oregano until the skin crackles and the potatoes drink up every golden "
                       "drop, served with cool tzatziki, briny olives and feta.",
        "ingredients": [
            ("2 lb", "Bone-In Chicken Thighs (per lb)", 2),
            ("2 lb, in wedges", "Yukon Gold Potatoes (3 lb Bag)", 1),
            ("2", "Lemon", 2),
            ("6 cloves", "Garlic Bulb", 1),
            ("1 tbsp", "Dried Oregano (0.75 oz)", 1),
            ("1/4 cup", "Extra Virgin Olive Oil (500 ml)", 1),
            ("1, in wedges", "Red Onion", 1),
            ("1/2 cup", "Kalamata Olives (6 oz)", 1),
            ("1/2 cup crumbled", "Feta Cheese (6 oz)", 1),
            ("1 cup", "Tzatziki (12 oz)", 1),
        ],
        "steps": [
            "Whisk the olive oil, lemon juice, garlic, oregano, salt and pepper.",
            "Toss the chicken, potatoes and onion in the marinade and spread on a sheet pan.",
            "Roast skin-side up at 425F for 45 minutes, until the skin is crisp and golden.",
            "Scatter the olives over the pan for the last 5 minutes.",
            "Top with feta and serve with tzatziki and lemon wedges.",
        ],
    },
    {
        "name": "Roasted Butternut Squash Soup with Brown Butter Sage",
        "description": "Caramelized roasted butternut squash blended into a velvet-smooth soup with a "
                       "whisper of nutmeg and maple, finished with crispy brown-butter sage leaves "
                       "and toasted pumpkin seeds. Autumn in a bowl.",
        "ingredients": [
            ("1 large, cubed", "Butternut Squash", 1),
            ("1, chopped", "Yellow Onion", 1),
            ("2, chopped", "Carrots (2 lb Bag)", 1),
            ("4 cups", "Vegetable Broth (32 oz)", 1),
            ("1/2 cup", "Heavy Whipping Cream (Pint)", 1),
            ("1 tbsp", "Pure Maple Syrup (12 oz)", 1),
            ("1/4 tsp", "Ground Nutmeg (1.5 oz)", 1),
            ("4 tbsp", "Unsalted Butter (1 lb)", 1),
            ("12 leaves", "Fresh Sage (0.75 oz)", 1),
            ("1/4 cup", "Pumpkin Seeds (8 oz)", 1),
            ("1 loaf", "Sourdough Loaf", 1),
        ],
        "steps": [
            "Roast the squash, onion and carrots at 425F for 35 minutes until caramelized.",
            "Simmer the roasted vegetables in the broth for 10 minutes, then blend until silky.",
            "Stir in the cream, maple syrup and nutmeg, and season to taste.",
            "Cook the butter until nutty and brown, then fry the sage leaves in it until crisp.",
            "Ladle the soup, drizzle with brown butter and top with sage and toasted pumpkin seeds.",
        ],
    },
    {
        "name": "Blistered Margherita Pizza",
        "description": "A chewy, leopard-spotted crust topped with bright crushed San Marzano "
                       "tomatoes, milky fresh mozzarella and torn basil, finished with a ribbon of "
                       "good olive oil and a pinch of flaky salt.",
        "ingredients": [
            ("1 lb", "Pizza Dough (1 lb)", 1),
            ("1/2 can, crushed by hand", "San Marzano Tomatoes (28 oz)", 1),
            ("8 oz, torn", "Fresh Mozzarella (8 oz)", 1),
            ("1 handful", "Fresh Basil (0.75 oz)", 1),
            ("1 clove, grated", "Garlic Bulb", 1),
            ("2 tbsp", "Extra Virgin Olive Oil (500 ml)", 1),
            ("1 pinch", "Flaky Sea Salt (8.5 oz)", 1),
            ("2 tbsp, for dusting", "All-Purpose Flour (5 lb)", 1),
        ],
        "steps": [
            "Heat the oven as hot as it goes (500F+) with a pizza stone or sheet pan inside.",
            "Crush the tomatoes with the garlic, a pinch of salt and a little olive oil.",
            "Stretch the dough on a floured surface into a 12-inch round.",
            "Spread a thin layer of sauce, scatter the mozzarella and bake 8 to 10 minutes.",
            "Finish with fresh basil, a drizzle of olive oil and flaky salt.",
        ],
    },
    {
        "name": "Smoky Barbecue Pulled Pork Sandwiches",
        "description": "Pork shoulder rubbed with smoked paprika and brown sugar, braised low and "
                       "slow until it shreds at the touch of a fork, tossed in tangy barbecue sauce "
                       "and piled high on soft buns with crunchy cider slaw.",
        "ingredients": [
            ("3 lb", "Pork Shoulder (per lb)", 3),
            ("2 tbsp", "Smoked Paprika (2 oz)", 1),
            ("2 tbsp", "Dark Brown Sugar (2 lb)", 1),
            ("1 tbsp", "Garlic Powder (3 oz)", 1),
            ("1 tsp", "Ground Cumin (2 oz)", 1),
            ("1, sliced", "Yellow Onion", 1),
            ("1 1/2 cups", "Barbecue Sauce (18 oz)", 1),
            ("1/4 cup", "Apple Cider Vinegar (32 oz)", 1),
            ("1 bag", "Coleslaw Mix (14 oz)", 1),
            ("1/4 cup", "Mayonnaise", 1),
            ("8", "Hamburger Bun", 1),
            ("for serving", "Dill Pickle Spears (24 oz)", 1),
        ],
        "steps": [
            "Rub the pork with paprika, brown sugar, garlic powder, cumin and salt.",
            "Set it on the onions in a covered pot with 1/2 cup water and half the vinegar.",
            "Braise at 300F for 4 hours, until it shreds easily.",
            "Shred the pork and toss it with barbecue sauce and some of the cooking juices.",
            "Toss the slaw with mayonnaise and the remaining vinegar, then pile everything on buns.",
        ],
    },
    {
        "name": "Tamarind Shrimp Pad Thai",
        "description": "Silky rice noodles wok-tossed in a sweet, tangy tamarind sauce with juicy "
                       "shrimp, soft scrambled egg and crunchy bean sprouts, showered with crushed "
                       "roasted peanuts, scallions and a squeeze of lime.",
        "ingredients": [
            ("8 oz", "Pad Thai Rice Noodles (14 oz)", 1),
            ("3/4 lb, peeled", "Large Shrimp (per lb)", 0.75),
            ("3 tbsp", "Tamarind Paste (8 oz)", 1),
            ("3 tbsp", "Fish Sauce (6.76 oz)", 1),
            ("2 tbsp", "Palm Sugar (8 oz)", 1),
            ("2", "Large Eggs", 1),
            ("3 cloves", "Garlic Bulb", 1),
            ("2 tbsp", "Peanut Oil (24 oz)", 1),
            ("2 cups", "Bean Sprouts (12 oz)", 1),
            ("4, cut in 1-inch pieces", "Green Onions (Bunch)", 1),
            ("1/3 cup, crushed", "Roasted Peanuts (16 oz)", 1),
            ("1/2 tsp", "Red Pepper Flakes (1.5 oz)", 1),
            ("2", "Lime", 2),
        ],
        "steps": [
            "Soak the noodles in warm water for 30 minutes and drain.",
            "Stir the tamarind, fish sauce and palm sugar over low heat until the sugar dissolves.",
            "Stir-fry the garlic and shrimp in peanut oil, push them aside and scramble the eggs.",
            "Add the noodles and sauce and toss until the noodles are tender and coated.",
            "Toss in the sprouts and scallions, then top with peanuts, chili flakes and lime.",
        ],
    },
    {
        "name": "Harissa Shakshuka with Feta and Warm Pita",
        "description": "Eggs gently poached in a bubbling, smoky sauce of tomatoes, sweet peppers, "
                       "cumin and harissa, crowned with creamy feta and fresh herbs. Breakfast for "
                       "dinner, meant for dragging warm pita through.",
        "ingredients": [
            ("6", "Large Eggs", 1),
            ("1 can", "Crushed Tomatoes (28 oz)", 1),
            ("1, sliced", "Red Bell Pepper", 1),
            ("1, diced", "Yellow Onion", 1),
            ("3 cloves", "Garlic Bulb", 1),
            ("1 tbsp", "Harissa Paste (10 oz)", 1),
            ("1 tsp", "Ground Cumin (2 oz)", 1),
            ("1 tsp", "Smoked Paprika (2 oz)", 1),
            ("2 tbsp", "Extra Virgin Olive Oil (500 ml)", 1),
            ("1/2 cup crumbled", "Feta Cheese (6 oz)", 1),
            ("1/4 cup chopped", "Fresh Flat-Leaf Parsley (Bunch)", 1),
            ("6 rounds", "Pita Bread (6 ct)", 1),
        ],
        "steps": [
            "Soften the onion and pepper in olive oil for 8 minutes, then add the garlic and spices.",
            "Stir in the harissa and tomatoes and simmer 10 minutes until thick.",
            "Make six wells in the sauce and crack an egg into each.",
            "Cover and cook on low for 6 to 8 minutes, until the whites set and the yolks stay runny.",
            "Scatter with feta and parsley and serve with warm pita.",
        ],
    },
    {
        "name": "Ribeye Steak Frites with Garlic Herb Butter",
        "description": "A thick, beautifully marbled ribeye seared to a deep mahogany crust and "
                       "rested to rosy perfection, topped with melting garlic-herb butter and served "
                       "beside a heap of crisp, golden, salty fries.",
        "ingredients": [
            ("2 lb (2 thick steaks)", "Ribeye Steak (per lb)", 2),
            ("1 bag", "Frozen French Fries (32 oz)", 1),
            ("4 tbsp, softened", "Unsalted Butter (1 lb)", 1),
            ("2 cloves", "Garlic Bulb", 1),
            ("1 tbsp chopped", "Fresh Chives (0.75 oz)", 1),
            ("1 tbsp chopped", "Fresh Flat-Leaf Parsley (Bunch)", 1),
            ("2 sprigs", "Fresh Rosemary (0.75 oz)", 1),
            ("2 tbsp", "Vegetable Oil (48 oz)", 1),
            ("to finish", "Flaky Sea Salt (8.5 oz)", 1),
            ("to taste", "Black Peppercorns (4 oz)", 1),
        ],
        "steps": [
            "Mash the butter with grated garlic, chives and parsley, then chill it.",
            "Bake the fries at 425F according to the package until extra crisp.",
            "Season the steaks generously and sear in a smoking-hot pan for 4 minutes per side.",
            "Baste with a knob of butter and the rosemary, then rest 8 minutes.",
            "Slice, top with herb butter and flaky salt, and serve with the fries.",
        ],
    },
    {
        "name": "Tuscan Sausage, White Bean and Kale Soup",
        "description": "Browned Italian sausage, creamy cannellini beans and silky lacinato kale "
                       "simmered in a garlicky, rosemary-scented tomato broth, finished with a snowfall "
                       "of parmesan. Hearty, rustic and soul-warming.",
        "ingredients": [
            ("1 lb", "Sweet Italian Sausage (1 lb)", 1),
            ("2 cans, drained", "Cannellini Beans (15 oz)", 2),
            ("1 bunch, chopped", "Lacinato Kale (Bunch)", 1),
            ("1, diced", "Yellow Onion", 1),
            ("2, diced", "Carrots (2 lb Bag)", 1),
            ("4 cloves", "Garlic Bulb", 1),
            ("6 cups", "Chicken Broth (32 oz)", 2),
            ("1 can", "Diced Tomatoes (14.5 oz)", 1),
            ("1 sprig", "Fresh Rosemary (0.75 oz)", 1),
            ("1/2 tsp", "Red Pepper Flakes (1.5 oz)", 1),
            ("1/2 cup", "Grated Parmesan (8 oz)", 1),
            ("1 loaf", "Ciabatta Loaf", 1),
        ],
        "steps": [
            "Brown the sausage, breaking it up, then add the onion and carrot and cook until soft.",
            "Add the garlic and chili flakes for 1 minute.",
            "Pour in the broth, tomatoes, beans and rosemary and simmer 20 minutes.",
            "Stir in the kale and cook 5 minutes until silky.",
            "Serve topped with parmesan and toasted ciabatta.",
        ],
    },
    {
        "name": "Miso-Glazed Cod with Sesame Bok Choy",
        "description": "Buttery cod fillets brushed with a sweet, savory white miso and mirin glaze "
                       "and broiled until caramelized and flaky, served with garlicky seared baby "
                       "bok choy over sticky sushi rice.",
        "ingredients": [
            ("1 1/2 lb (4 fillets)", "Cod Fillet (per lb)", 1.5),
            ("1/4 cup", "White Miso Paste (14 oz)", 1),
            ("2 tbsp", "Mirin (10 oz)", 1),
            ("1 tbsp", "Light Brown Sugar (2 lb)", 1),
            ("1 tbsp", "Soy Sauce (15 oz)", 1),
            ("1 lb, halved", "Baby Bok Choy (1 lb)", 1),
            ("2 cloves", "Garlic Bulb", 1),
            ("1 tsp", "Toasted Sesame Oil (5 oz)", 1),
            ("1 tbsp", "Toasted Sesame Seeds (2 oz)", 1),
            ("1 1/2 cups", "Sushi Rice (2 lb)", 1),
            ("2, sliced", "Green Onions (Bunch)", 1),
        ],
        "steps": [
            "Rinse and cook the sushi rice.",
            "Whisk the miso, mirin, brown sugar and soy sauce, and coat the cod in it.",
            "Broil the cod 6 inches from the heat for 8 to 10 minutes until caramelized and flaky.",
            "Sear the bok choy cut-side down in sesame oil, then add the garlic and a splash of water.",
            "Serve the cod over rice with the bok choy, scallions and sesame seeds.",
        ],
    },
    {
        "name": "Chicken Enchiladas Verdes",
        "description": "Tender shredded chicken and melty Monterey Jack rolled into soft corn "
                       "tortillas, smothered in tangy tomatillo salsa verde and sour cream, then "
                       "baked until bubbling and golden at the edges.",
        "ingredients": [
            ("1, shredded", "Rotisserie Chicken", 1),
            ("12", "Corn Tortillas (30 ct)", 1),
            ("2 cups", "Salsa Verde (16 oz)", 1),
            ("2 cups shredded", "Monterey Jack Cheese (8 oz)", 1),
            ("1/2 cup", "Sour Cream (16 oz)", 1),
            ("1 can", "Diced Green Chiles (4 oz)", 1),
            ("1, diced", "White Onion", 1),
            ("1 tsp", "Ground Cumin (2 oz)", 1),
            ("1/4 cup chopped", "Fresh Cilantro (Bunch)", 1),
            ("1, sliced", "Avocado", 1),
            ("1", "Lime", 1),
        ],
        "steps": [
            "Mix the chicken with the green chiles, half the onion, cumin and 1 cup of the cheese.",
            "Blend the salsa verde with the sour cream.",
            "Warm the tortillas, fill and roll them, and lay them seam-side down in a baking dish.",
            "Pour the sauce over, top with the remaining cheese and bake at 375F for 20 minutes.",
            "Finish with the remaining onion, cilantro, avocado and lime.",
        ],
    },
    {
        "name": "Classic Bolognese Lasagna",
        "description": "Layer upon layer of tender pasta, slow-simmered beef and pork bolognese, "
                       "creamy ricotta and molten mozzarella, baked until bubbling with a golden, "
                       "crisp-edged top.",
        "ingredients": [
            ("12 sheets", "Lasagna Noodles (1 lb)", 1),
            ("1 lb", "Ground Beef 80/20 (1 lb)", 1),
            ("1 lb", "Ground Pork (1 lb)", 1),
            ("1 jar", "Marinara Sauce (24 oz)", 1),
            ("1 can", "Crushed Tomatoes (28 oz)", 1),
            ("1, diced", "Yellow Onion", 1),
            ("4 cloves", "Garlic Bulb", 1),
            ("1 tbsp", "Italian Seasoning (0.75 oz)", 1),
            ("15 oz", "Ricotta Cheese (15 oz)", 1),
            ("1", "Large Eggs", 1),
            ("16 oz, shredded", "Low-Moisture Mozzarella (16 oz)", 1),
            ("1/2 cup", "Grated Parmesan (8 oz)", 1),
            ("1 handful", "Fresh Basil (0.75 oz)", 1),
        ],
        "steps": [
            "Brown the beef and pork with the onion and garlic.",
            "Add the marinara, crushed tomatoes and Italian seasoning and simmer 30 minutes.",
            "Mix the ricotta, egg, half the parmesan and chopped basil. Boil the noodles until just tender.",
            "Layer sauce, noodles, ricotta and mozzarella three times, ending with sauce and cheese.",
            "Bake covered at 375F for 25 minutes, then uncovered for 20. Rest 15 minutes before slicing.",
        ],
    },
    {
        "name": "Spiced Moroccan Chickpea Tagine",
        "description": "Chickpeas, sweet potatoes and plump dried apricots stewed with ras el hanout, "
                       "cinnamon and preserved lemon into a fragrant, sweet-savory tagine, served over "
                       "fluffy couscous with toasted almonds and fresh mint.",
        "ingredients": [
            ("2 cans, drained", "Chickpeas (15 oz)", 2),
            ("2, cubed", "Sweet Potato", 2),
            ("1, diced", "Yellow Onion", 1),
            ("3 cloves", "Garlic Bulb", 1),
            ("1 can", "Diced Tomatoes (14.5 oz)", 1),
            ("2 tsp", "Ras el Hanout (1.5 oz)", 1),
            ("1 stick", "Cinnamon Sticks (1 oz)", 1),
            ("1/2 cup, halved", "Dried Apricots (6 oz)", 1),
            ("1/2, rind chopped", "Preserved Lemons (8 oz)", 1),
            ("3 cups", "Vegetable Broth (32 oz)", 1),
            ("2 tbsp", "Extra Virgin Olive Oil (500 ml)", 1),
            ("1 1/2 cups", "Couscous (10 oz)", 1),
            ("1/4 cup, toasted", "Sliced Almonds (6 oz)", 1),
            ("1/4 cup leaves", "Fresh Mint (0.75 oz)", 1),
        ],
        "steps": [
            "Soften the onion in olive oil, then add the garlic, ras el hanout and cinnamon stick.",
            "Add the sweet potatoes, tomatoes, chickpeas, apricots and broth.",
            "Simmer covered for 25 minutes until the sweet potatoes are tender, then add the preserved lemon.",
            "Pour boiling water over the couscous, cover for 5 minutes and fluff with a fork.",
            "Spoon the tagine over the couscous and top with almonds and mint.",
        ],
    },
    {
        "name": "Cajun Shrimp and Andouille Jambalaya",
        "description": "A smoky one-pot Louisiana feast of plump shrimp, spicy andouille and "
                       "long-grain rice simmered with onion, celery and bell pepper in a rich, "
                       "Cajun-spiced tomato broth.",
        "ingredients": [
            ("1 lb, peeled", "Large Shrimp (per lb)", 1),
            ("12 oz, sliced", "Andouille Sausage (12 oz)", 1),
            ("1 1/2 cups", "Long Grain White Rice (2 lb)", 1),
            ("1, diced", "Yellow Onion", 1),
            ("2 stalks, diced", "Celery", 1),
            ("1, diced", "Green Bell Pepper", 1),
            ("4 cloves", "Garlic Bulb", 1),
            ("1 can", "Diced Tomatoes (14.5 oz)", 1),
            ("3 cups", "Chicken Broth (32 oz)", 1),
            ("2 tbsp", "Cajun Seasoning (5 oz)", 1),
            ("2", "Bay Leaves (0.12 oz)", 1),
            ("3, sliced", "Green Onions (Bunch)", 1),
            ("to taste", "Louisiana Hot Sauce (6 oz)", 1),
        ],
        "steps": [
            "Brown the andouille in a heavy pot and set aside.",
            "Cook the onion, celery and bell pepper in the drippings until soft, then add the garlic.",
            "Stir in the rice, Cajun seasoning, tomatoes, broth, bay leaves and sausage.",
            "Cover and simmer 20 minutes, then nestle in the shrimp and cook 5 minutes more.",
            "Fluff, top with scallions and serve with hot sauce.",
        ],
    },
    {
        "name": "Lemongrass Pork Banh Mi",
        "description": "Caramelized lemongrass pork tucked into a crackly baguette with tangy "
                       "quick-pickled carrot and daikon, cool cucumber, fresh cilantro, sliced "
                       "jalapeno and a swipe of sriracha mayo.",
        "ingredients": [
            ("1 1/2 lb, thinly sliced", "Boneless Pork Chops (per lb)", 1.5),
            ("2 stalks, minced", "Lemongrass (2 Stalks)", 1),
            ("2 tbsp", "Fish Sauce (6.76 oz)", 1),
            ("2 tbsp", "Light Brown Sugar (2 lb)", 1),
            ("3 cloves", "Garlic Bulb", 1),
            ("1 cup", "Shredded Carrots (10 oz)", 1),
            ("1/2, julienned", "Daikon Radish", 1),
            ("1/2 cup", "Rice Vinegar (12 oz)", 1),
            ("1, sliced", "Cucumber", 1),
            ("1, sliced", "Jalapeno Peppers (per lb)", 0.25),
            ("1/2 cup leaves", "Fresh Cilantro (Bunch)", 1),
            ("1/4 cup", "Mayonnaise", 1),
            ("1 tbsp", "Sriracha (17 oz)", 1),
            ("2 loaves", "French Baguette", 2),
        ],
        "steps": [
            "Pickle the carrot and daikon in the rice vinegar with a pinch of sugar and salt for 30 minutes.",
            "Marinate the pork with lemongrass, fish sauce, brown sugar and garlic for 30 minutes.",
            "Sear the pork in a very hot pan until caramelized at the edges.",
            "Stir the mayonnaise and sriracha together and split and toast the baguettes.",
            "Fill with sriracha mayo, pork, pickles, cucumber, jalapeno and cilantro.",
        ],
    },
    {
        "name": "Golden Seared Scallops with Lemon Brown Butter",
        "description": "Sweet sea scallops seared to a deep golden crust and spooned with nutty brown "
                       "butter, capers and lemon, served over creamy parmesan orzo with tender-crisp "
                       "asparagus. Date-night elegant, weeknight easy.",
        "ingredients": [
            ("1 lb", "Sea Scallops (per lb)", 1),
            ("4 tbsp", "Unsalted Butter (1 lb)", 1),
            ("1 tbsp", "Capers (3.5 oz)", 1),
            ("1", "Lemon", 1),
            ("1 cup", "Orzo (1 lb)", 1),
            ("3 cups", "Chicken Broth (32 oz)", 1),
            ("1/2 cup", "Grated Parmesan (8 oz)", 1),
            ("1 lb, trimmed", "Asparagus (1 lb)", 1),
            ("2 cloves", "Garlic Bulb", 1),
            ("1 tbsp", "Avocado Oil (500 ml)", 1),
            ("2 tbsp chopped", "Fresh Flat-Leaf Parsley (Bunch)", 1),
        ],
        "steps": [
            "Simmer the orzo in the broth until creamy, then stir in the garlic and parmesan.",
            "Saute the asparagus in a little butter until bright green and tender-crisp.",
            "Pat the scallops very dry, season and sear in hot avocado oil for 2 minutes per side.",
            "Brown the remaining butter, then add the capers, lemon juice and parsley.",
            "Plate the orzo and asparagus, top with scallops and spoon over the brown butter.",
        ],
    },
    {
        "name": "Molten Chocolate Lava Cakes",
        "description": "Individual dark chocolate cakes with a delicate, crackly crust that gives way "
                       "to a warm, molten river of bittersweet chocolate, dusted with powdered sugar "
                       "and served with cold vanilla ice cream and fresh raspberries.",
        "ingredients": [
            ("4 oz, chopped", "Bittersweet Baking Chocolate (4 oz)", 1),
            ("1/2 cup", "Unsalted Butter (1 lb)", 1),
            ("2 whole + 2 yolks", "Large Eggs", 1),
            ("1/4 cup", "Granulated Sugar (4 lb)", 1),
            ("2 tbsp", "All-Purpose Flour (5 lb)", 1),
            ("1 tsp", "Pure Vanilla Extract (2 oz)", 1),
            ("1 tbsp, for the ramekins", "Unsweetened Cocoa Powder (8 oz)", 1),
            ("for dusting", "Powdered Sugar (2 lb)", 1),
            ("4 scoops", "Vanilla Ice Cream", 1),
            ("1 cup", "Raspberries (6 oz)", 1),
        ],
        "steps": [
            "Butter four ramekins and dust them with cocoa powder. Heat the oven to 425F.",
            "Melt the chocolate and butter together until smooth.",
            "Whisk the eggs, yolks, sugar and vanilla until pale, then fold in the chocolate and flour.",
            "Divide among the ramekins and bake 12 to 13 minutes, until the edges are set but the centers jiggle.",
            "Rest 1 minute, invert onto plates, dust with powdered sugar and serve with ice cream and berries.",
        ],
    },
    {
        "name": "Lemon Ricotta Pancakes with Blueberry Compote",
        "description": "Tall, cloud-soft pancakes made tender with whole-milk ricotta and bright "
                       "lemon zest, griddled golden in butter and draped in warm, jammy blueberry "
                       "compote and real maple syrup.",
        "ingredients": [
            ("1 1/2 cups", "All-Purpose Flour (5 lb)", 1),
            ("1 cup", "Ricotta Cheese (15 oz)", 1),
            ("1 cup", "Whole Milk", 1),
            ("3", "Large Eggs", 1),
            ("2, zested and juiced", "Lemon", 2),
            ("3 tbsp", "Granulated Sugar (4 lb)", 1),
            ("2 tsp", "Baking Powder (8.1 oz)", 1),
            ("1 tsp", "Pure Vanilla Extract (2 oz)", 1),
            ("2 cups", "Blueberries (6 oz)", 2),
            ("3 tbsp", "Unsalted Butter (1 lb)", 1),
            ("for serving", "Pure Maple Syrup (12 oz)", 1),
        ],
        "steps": [
            "Simmer the blueberries with 1 tbsp sugar and a squeeze of lemon until jammy.",
            "Whisk the flour, the remaining sugar, baking powder and a pinch of salt.",
            "Whisk the ricotta, milk, egg yolks, vanilla and lemon zest, then stir into the dry mix.",
            "Beat the egg whites to soft peaks and gently fold them into the batter.",
            "Griddle in butter until golden, then top with compote and maple syrup.",
        ],
    },
    {
        "name": "Mediterranean Lamb Kofta with Herbed Yogurt",
        "description": "Juicy, charred lamb kofta seasoned with cumin, coriander and fresh mint, "
                       "served on warm pita with garlicky herbed yogurt, a crisp cucumber-tomato "
                       "salad and a sprinkle of tangy sumac.",
        "ingredients": [
            ("1 1/2 lb", "Ground Lamb (1 lb)", 2),
            ("1/2, grated", "Red Onion", 1),
            ("3 cloves", "Garlic Bulb", 1),
            ("1 tsp", "Ground Cumin (2 oz)", 1),
            ("1 tsp", "Ground Coriander (1.5 oz)", 1),
            ("1/2 cup chopped", "Fresh Mint (0.75 oz)", 1),
            ("1/2 cup chopped", "Fresh Flat-Leaf Parsley (Bunch)", 1),
            ("1 cup", "Plain Greek Yogurt (32 oz)", 1),
            ("1, diced", "English Cucumber", 1),
            ("1 cup, halved", "Cherry Tomatoes (1 pint)", 1),
            ("1", "Lemon", 1),
            ("1 tsp", "Sumac (2 oz)", 1),
            ("6 rounds", "Pita Bread (6 ct)", 1),
        ],
        "steps": [
            "Mix the lamb with the onion, two-thirds of the garlic, cumin, coriander and half the herbs.",
            "Shape into 12 oblong kofta around skewers and chill 15 minutes.",
            "Stir the yogurt with the remaining garlic and herbs, lemon juice and salt.",
            "Grill or pan-sear the kofta 8 to 10 minutes, turning, until charred and cooked through.",
            "Serve on warm pita with the yogurt, cucumber-tomato salad and a dusting of sumac.",
        ],
    },
]
