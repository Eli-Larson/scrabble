#SCRABBLE

letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
points = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 4, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10]

#using list comprehension to turn the two lists into a dictionary to map the letter to its points value
letter_to_points = {key:value for key, value in zip(letters, points)}

#adding a new element to the dictionary
letter_to_points[" "] = 0

#function that takes in a word and returns the amount of points that word is worth
def score_word(word):
  point_total = 0
  for character in word:
    point_total += letter_to_points.get(character, 0)
  return point_total
brownie_points = score_word("BROWNIE")

#Dictionary that maps players and words they have played
player_to_words = {"player1": ["BLUE", "TENNIS", "EXIT"], "wordNerd": ["EARTH", "EYES", "MACHINE"], "Lexi Con": ["ERASER", "BELLY", "HUSKY"], "Prof Reader": ["ZAP", "COMA", "PERIOD"]}

#function to get each players total points
player_to_points = {}

for player, words in player_to_words.items():
  player_points = 0
  for word in words:
    player_points += score_word(word)
  player_to_points[player] = player_points
print(player_to_points)

print(brownie_points)
  