import pandas as pd
import sqlite3

c=sqlite3.connect("restaurant.db")
x=c.cursor()
x.executescript("""
DROP TABLE IF EXISTS recipe;
DROP TABLE IF EXISTS ingredients;
                CREATE TABLE recipe(
                recipe_no INT PRIMARY KEY,
                recipe_name TEXT,
                style TEXT,
                prep_time_min FLOAT
                );
                CREATE TABLE ingredients(
                ingredient_no INT PRIMARY KEY,
                ingredient_name TEXT,
                weight_g INT,
                recipe_no INT
                );
""")
c.commit()
print("Arjun's Restaurant is Best")
x.executescript("""
INSERT INTO recipe(recipe_no, recipe_name, style, prep_time_min) VALUES
                (1, 'Shawarma', 'Turkish', 10),
                (2, 'Biryani', 'Indian', 160),
                (3, 'Pizza', 'Italian', 25),
                (4, 'Burger', 'American', 6),
                (5, 'Pasta', 'Italian', 30),
                (6, 'Rice', 'Chinese', 2),
                (7, 'Idli', 'Indian', 15);
INSERT INTO ingredients(ingredient_no, ingredient_name, weight_g, recipe_no) VALUES
                (1, 'Chicken', 5000, 1),
                (2, 'Tomato', 100, 2),
                (3, 'Leaves', 20, 3),
                (4, 'Potato', 75, 4),
                (5, 'Flour', 1000, 5),
                (6, 'Egg', 50, 6),
                (7, 'Laptop', 2000, 7),
                (8, 'Water', 1250, 8);
""")
rec=pd.read_sql("""SELECT recipe_no AS ID, recipe_name AS dish, style AS cuisine, prep_time_min AS minutes FROM recipe;""",c)
print(rec)
inge=pd.read_sql("""SELECT ingredient_no AS ID, ingredient_name AS ing_name, weight_g AS amount FROM ingredients;""",c)
print(inge)
join=pd.read_sql("""SELECT r.recipe_no AS ID, r.recipe_name AS dish, r.style AS cuisine, r.prep_time_min AS minutes FROM recipe AS r INNER JOIN ingredients AS ing WHERE r.recipe_no=ing.recipe_no;""",c)
print(join)
heavy=pd.read_sql("""SELECT recipe_no AS ID, recipe_name AS dish FROM recipe WHERE recipe_no IN (SELECT ingredient_name FROM ingredients WHERE weight_g>300);""",c)
print(heavy)
quick=pd.read_sql("""SELECT recipe_no AS ID, recipe_name AS dish FROM recipe WHERE prep_time_min = (SELECT MIN(prep_time_min) FROM recipe);""",c)
print(quick)
c.close()