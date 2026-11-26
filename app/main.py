lucky_number = 777
pi = 3.14
one_is_a_prime_number = False
name = "Richard"
my_favourite_films = [
    "The Shawshank Redemption",
    "The Lord of the Rings: The Return of the King",
    "Pulp Fiction",
    "The Good, the Bad and the Ugly",
    "The Matrix",
]
profile_info = ("michel", "michel@gmail.com", "12345678")
marks = {
    "John": 4,
    "Sergio": 3,
}
collection_of_coins = {1, 2, 25}

# Initializing the set of variables
variables = [lucky_number, pi, one_is_a_prime_number, name, my_favourite_films, profile_info, marks, collection_of_coins]

# Defining the immutable variables
immutable_variables = (int, float, bool, str, tuple, bytes, frozenset)

# Initializing the result's variable as dictionnarzy
result = {
    "immutable":[],
    "mutable":[]
}

for arg in variables:
    if type(arg) in immutable_variables:
        result["immutable"].append(arg)
    else:
        result["mutable"].append(arg)
        
print(result)
