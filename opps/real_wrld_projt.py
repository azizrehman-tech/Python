# #Project No 1**************** Movie Collection Manager************************

# class Movie:
#     def __init__(self,title,director,year,genre,rating,watched=False):
#         self.title = title
#         self.director = director
#         self.year = year
#         self.genre = genre
#         self.rating = rating
#         self.watched = watched
        
#     def display_info(self):
        
#         status="Watched" if self.watched else "Not Watched"
#         print(f"Title: {self.title}")
#         print(f"Director: {self.director}")
#         print(f"Year: {self.year}")
#         print(f"Genre: {self.genre}")
#         print(f"Rating: {self.rating}/10")
#         print(f"Status: {status}")
    
#     def marked_as_watched(self):
#         self.watched = True
#         print(f"Movie '{self.title}' marked as watched.")
        
    
#     def is_recent(self):
#         return self.year >= 2020
    
#     def is_highly_rated(self):
#         return self.rating >= 8.0
    
    
#     def __str__(self):
#         status="Watched" if self.watched else "Not Watched"
#         return f"{self.title} ({self.year}) - Directed by {self.director}, Genre: {self.genre}, Rating: {self.rating}/10, Status: {status}"
    
#     def __repr__(self):
#         return f"Movie({self.title!r}, {self.director!r}, {self.year}, {self.genre!r}, {self.rating})"

    
#     def __eq__(self, other):
#         return self.title==other.title and self.director==other.director
    

    
# class MovieCollection:
#     def __init__(self,collectionName):
#         self.collectionName = collectionName
#         self.movies = []
    
#     def add_movie(self,movie:Movie):
#         self.movies.append(movie)
#         print(f"Movie '{movie.title}' added to the collection.")
        
#     def remove_movie(self,movie:Movie):
#         if movie in self.movies:
#             self.movies.remove(movie)
#             print(f"Movie '{movie.title}' removed from the collection.")
#         else:
#             print(f"Movie '{movie.title}' not found in the collection.")
#     @property       
#     def watched_percentage(self):
#         watched_count=sum(1 for movie in self.movies if movie.watched)
#         total=len(self.movies)
#         percentage=(watched_count/total)*100 if total>0 else 0
#         return percentage
    
#     def sort_movies(self,by="year"):
#         if by=="year":
#             self.movies.sort(key=lambda movie:movie.year)
#         elif by=="rating":
#             self.movies.sort(key=lambda movie:movie.rating,reverse=True)
#         elif by=="title":
#             self.movies.sort(key=lambda movie:movie.title)
#         else:
#             print("Invalid sort criteria. Use 'year', 'rating', or 'title'.")
            
#     def display_all(self):
#         print(f"Collection: {self.collectionName} ({len(self.movies)} movies)")
#         for movie in self.movies:
#             print(f" - {movie}")

        
#     def find_movies(self,title):
#         found=[movie for movie in self.movies if title.lower() in movie.title.lower()]
#         if found:
#             return found
#         else:
#             return "No movies found with that title."
        
#     def mark_movies_as_watched(self, titles):
#         for movie in self.movies:
#             if movie.title in titles:
#                 movie.marked_as_watched()
        
#     def get_by_genre(self,genre):
#         found=[movie for movie in self.movies if movie.genre.lower()==genre.lower()]
#         if found:
#             return found
#         else:
#             return "No movies found in that genre."
        
#     def top_rated_movie(self):
#         if not self.movies:
#             return "No movies in the collection."
#         top_movie=max(self.movies,key=lambda movie:movie.rating)
#         return top_movie
    
#     def get_average_rating(self):
#         if not self.movies:
#             return "No movies in the collection."
#         total_rating=sum(movie.rating for movie in self.movies)
#         average=total_rating/len(self.movies)
#         return average
      
#     def __len__(self):
#         return len(self.movies)
    
#     def __str__(self):
#         return f"Movie Collection: {self.collectionName} with {len(self.movies)} movies."
    
    
# def main():
#     collection=MovieCollection("My favourite Collection")
#     while True:
#         print("\n===== Movie Collection Program =====")
#         print("1. Add Movie")
#         print("2. Remove Movie")
#         print("3. Display All Movies")
#         print("4. Find Movies by Title")
#         print("5. Mark Movies as Watched")
#         print("6. Get Movies by Genre")
#         print("7. Get Top Rated Movie")
#         print("8. Get Average Rating")
#         print("9. Get Watched Percentage")
#         print("10. Sort Movies")
#         print("11. Exit")
#         choice=input("Enter your choice (1-11): ")
#         if choice=="1":
#             title=input("Enter movie title:")
#             director=input("Enter director name:")
#             year=int(input("Enter release year:"))
#             genre=input("Enter genre:")
#             rating=float(input("Enter rating (0-10):"))
#             movie=Movie(title,director,year,genre,rating)
#             collection.add_movie(movie)
            
#         elif choice=="2":
#             title=input("Enter movie title to remove:")
#             found=collection.find_movies(title)
#             if found:
#                 collection.remove_movie(found[0])
#             else:
#                 print("Movie not found.")
        
#         elif choice=="3":
#             collection.display_all()
            
#         elif choice=="4":
#             title=input("Enter movie title to search:")
#             found=collection.find_movies(title)
#             if found:
#                 for movie in found:
#                     movie.display_info()
#             else:
#                 print("Movie not found.")
        
#         elif choice=="5":
#             titles=input("Enter movie titles to mark as watched (comma separated):").split(",")
#             titles=[title.strip() for title in titles]
#             collection.mark_movies_as_watched(titles)
            
#         elif choice=="6":
#             genre=input("Enter genre to filter:")
#             found=collection.get_by_genre(genre)
#             if found:
#                 for movie in found:
#                     movie.display_info()
#             else:
#                 print("No movies found in that genre.")
        
#         elif choice=="7":
#             top=collection.top_rated_movie()
#             if top:
#                 print("Top Rated Movie:", top)
#             else:
#                 print("No movies in the collection.")
        
#         elif choice=="8":
#             average=collection.get_average_rating()
#             if average:
#                 print(f"Average Rating: {average:.2f}/10")
#             else:
#                 print("No movies in the collection.")
        
#         elif choice=="9":
#             percentage=collection.watched_percentage
#             print(f"Watched Percentage: {percentage:.2f}%")
        
#         elif choice=="10":
#             by=input("Sort by (year/rating/title):").lower()
#             collection.sort_movies(by)
#             print("Movies sorted.")
            
#         elif choice=="11":
#             print("Exiting the program. Goodbye!")
#             break

# if __name__ == "__main__":
#     main()
                
            
    
    
    
             
        
# movie=Movie("Inception","Christopher Nolan",2010,"Sci-Fi",8.8)
# movie1=Movie("Hi Speed","John Doe",2021,"Sci-Fi",7.5)
# movie.display_info()
# print(movie.is_recent())
# print(movie.is_highly_rated())
# collection=MovieCollection("My Favorite Movies")
# collection.add_movie(movie)
# collection.add_movie(movie1)
# print(collection.movies)
# print(collection.collectionName)
# print(collection.find_movies("hi dhdfh"))
# print(collection.get_by_genre("sci-Fi"))
# print(collection.top_rated_movie())
# print(collection.get_average_rating())
# print(collection.watched_percentage())
# movie.marked_as_watched()
# print(collection.watched_percentage())
# print(collection.sort_movies(by="year"))
# print(collection.movies) 

# class BankAccount:
#     def __init__(self,acc_number,name,balance=0.0):
#         self.acc_number=acc_number
#         self.name=name
#         self.__balance=balance
    
#     def deposit(self,amount):
#         if amount>0:
#             self.__balance+=amount
#             print(f"Deposited: ${amount:.2f}. New balance: ${self.__balance:.2f}")
#         else:
#             print("Deposit amount must be positive.")
        
#     def withdraw(self,amount):
#         if amount >0 and amount <= self.__balance:
#             self.__balance-=amount
#             print(f"Withdrew: ${amount:.2f}. New balance: ${self.__balance:.2f}")
#         else:
#             print("Insufficient funds or invalid amount.")
            
#     @property
#     def balance(self):
#         return self.__balance
#     @balance.setter
#     def balance(self,amount):
#         if amount>=0:
#             self.__balance=amount
#         else:
#             print("Balance cannot be negative.")
            
#     def display_info(self):
#         print(f"Account Number: {self.acc_number}")
#         print(f"Account Holder: {self.name}")
#         print(f"Balance: ${self.__balance:.2f}")
#     def __str__(self):
#         return f"BankAccount({self.acc_number}, {self.name}, Balance: ${self.__balance:.2f})"
        
# class Bank:
#     def __init__(self):
#       self.accounts=[]
      
#     def add_account(self,account:BankAccount):
#         self.accounts.append(account)
#         print(f"Account {account.acc_number} added.")
    
#     def remove_account(self,account:BankAccount):
#         if account in self.accounts:
#             self.accounts.remove(account)
#             print(f"Account {account.acc_number} removed.")
#         else:
#             print("Account not found.")
#     def find_account(self,acc_number):
#         for account in self.accounts:
#             if account.acc_number==acc_number:
#                 return account
#         return None 
#     def display_all_accounts(self):
#         for account in self.accounts:
#             account.display_info()
#             print("-----")
    
#     def remove_by_name(self,name):
#         found=[account for account in self.accounts if account.name.lower()==name.lower()]
#         for account in found:
#             self.accounts.remove(account)
#             print(f"Account {name} removed.")
#         if not found:
#             print("No accounts found with that name.")
#     def total_balance(self):
#         total=sum(account.balance for account in self.accounts)
#         return total
#     def __len__(self):
#         return len(self.accounts)
#     def __str__(self):
#         return f"Bank with {len(self.accounts)} accounts."
            

# def main():
#     bank=Bank()
#     while True:
#         print("\n===== Bank Account Management=====")
#         print("1. Add Account")
#         print("2. Remove Account")
#         print("3. Find Account")
#         print("4. Display All Accounts")
#         print("5. Remove Accounts by Name")
#         print("6. Total Balance of All Accounts")
#         print("7. Exit")
#         choice=input("Enter your choice (1-7): ")
#         if choice=="1":
#             acc_no=input("Enter account number:")
#             while True:
#                 name=input("Enter account holder name:")
#                 if not name.isalpha():
#                     print("Invalid name. Please enter alphabetic characters only.")
#                     continue
#                 break
#             while True:
#                 try:
#                     balance = float(input("Enter initial balance: "))
#                     if balance < 0:
#                         print("Balance cannot be negative. Please enter a valid amount.")
#                         continue
#                     break   
#                 except ValueError:
#                     print("Invalid balance. Please enter a numeric value.")
#             account=BankAccount(acc_no,name,balance)
#             bank.add_account(account)
        
#         elif choice=="2":
#             acc_no=input("Enter account number to remove:")
#             account=bank.find_account(acc_no)
#             if account:
#                 bank.remove_account(account)
#             else:
#                 print("Account not found.")
        
#         elif choice=="3":
#             acc_no=input("Enter account number to find:")
#             account=bank.find_account(acc_no)
#             if account:
#                 account.display_info()
#             else:
#                 print("Account not found.")
            
#         elif choice=="4":
#             bank.display_all_accounts()
#         elif choice=="5":
#             name=input("Enter account holder name to remove:")
#             bank.remove_by_name(name)
#         elif choice=="6":
#             total=bank.total_balance()
#             print(f"Total Balance of All Accounts: ${total:.2f}")
#         elif choice=="7":
#             print("Exiting the program. Goodbye!")
#             break

# if __name__ == "__main__":
#     main()
            
        
import os
from typing import List

class Movie:
    def __init__(self, title, director, year, genre, rating, watched=False):
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre
        self.rating = rating
        self.watched = watched

    def display_info(self):
        status = "Watched" if self.watched else "Not Watched"
        print(f"Title: {self.title}")
        print(f"Director: {self.director}")
        print(f"Year: {self.year}")
        print(f"Genre: {self.genre}")
        print(f"Rating: {self.rating}/10")
        print(f"Status: {status}")

    def marked_as_watched(self):
        self.watched = True
        print(f"Movie '{self.title}' marked as watched.")

    def is_recent(self):
        return self.year >= 2020

    def is_highly_rated(self):
        return self.rating >= 8.0

    def __str__(self):
        status = "Watched" if self.watched else "Not Watched"
        return f"{self.title} ({self.year}) - Directed by {self.director}, Genre: {self.genre}, Rating: {self.rating}/10, Status: {status}"

    def __repr__(self):
        return f"Movie({self.title!r}, {self.director!r}, {self.year}, {self.genre!r}, {self.rating}, {self.watched})"

    def __eq__(self, other):
        return isinstance(other, Movie) and self.title == other.title and self.director == other.director

    # --- Simple text-file helpers (delimiter-based) ---
    def to_line(self) -> str:
        """Serialize movie to a single line suitable for saving to a text file."""
        # Use '|' as delimiter. Ensure no newlines inside fields.
        safe_title = self.title.replace("\n", " ").replace("|", "/")
        safe_director = self.director.replace("\n", " ").replace("|", "/")
        safe_genre = self.genre.replace("\n", " ").replace("|", "/")
        return f"{safe_title}|{safe_director}|{self.year}|{safe_genre}|{self.rating}|{self.watched}\n"

    @staticmethod
    def from_line(line: str):
        """Deserialize a line from the text file into a Movie object.
        Returns None if line is invalid.
        """
        parts = line.strip().split("|")
        if len(parts) != 6:
            return None
        title, director, year, genre, rating, watched = parts
        try:
            return Movie(title=title,
                         director=director,
                         year=int(year),
                         genre=genre,
                         rating=float(rating),
                         watched=(watched == "True"))
        except ValueError:
            return None


class MovieCollection:
    def __init__(self, collectionName: str):
        self.collectionName = collectionName
        self.movies: List[Movie] = []

    def add_movie(self, movie: Movie):
        self.movies.append(movie)
        print(f"Movie '{movie.title}' added to the collection.")

    def remove_movie(self, movie: Movie):
        if movie in self.movies:
            self.movies.remove(movie)
            print(f"Movie '{movie.title}' removed from the collection.")
        else:
            print(f"Movie '{movie.title}' not found in the collection.")

    @property
    def watched_percentage(self) -> float:
        watched_count = sum(1 for movie in self.movies if movie.watched)
        total = len(self.movies)
        return (watched_count / total) * 100 if total > 0 else 0.0

    def sort_movies(self, by="year"):
        if by == "year":
            self.movies.sort(key=lambda movie: movie.year)
        elif by == "rating":
            self.movies.sort(key=lambda movie: movie.rating, reverse=True)
        elif by == "title":
            self.movies.sort(key=lambda movie: movie.title)
        else:
            print("Invalid sort criteria. Use 'year', 'rating', or 'title'.")

    def display_all(self):
        print(f"Collection: {self.collectionName} ({len(self.movies)} movies)")
        for movie in self.movies:
            print(f" - {movie}")

    def find_movies(self, title: str) -> List[Movie]:
        return [movie for movie in self.movies if title.lower() in movie.title.lower()]

    def mark_movies_as_watched(self, titles: List[str]):
        for movie in self.movies:
            if movie.title in titles:
                movie.marked_as_watched()

    def get_by_genre(self, genre: str) -> List[Movie]:
        return [movie for movie in self.movies if movie.genre.lower() == genre.lower()]

    def top_rated_movie(self):
        if not self.movies:
            return None
        return max(self.movies, key=lambda movie: movie.rating)

    def get_average_rating(self):
        if not self.movies:
            return None
        return sum(movie.rating for movie in self.movies) / len(self.movies)

    def __len__(self):
        return len(self.movies)

    def __str__(self):
        return f"Movie Collection: {self.collectionName} with {len(self.movies)} movies."

    # --- Simple text-file persistence ---
    def save_to_file(self, filename: str):
        try:
            with open(filename, "w", encoding="utf-8") as f:
                for movie in self.movies:
                    f.write(movie.to_line())
            print(f"Collection saved to '{filename}'.")
        except Exception as e:
            print(f"Error saving to file '{filename}': {e}")

    def load_from_file(self, filename: str):
        if not os.path.exists(filename):
            print(f"No save file at '{filename}'. Starting with an empty collection.")
            return
        try:
            loaded = []
            with open(filename, "r", encoding="utf-8") as f:
                for line in f:
                    movie = Movie.from_line(line)
                    if movie:
                        loaded.append(movie)
            self.movies = loaded
            print(f"Loaded {len(self.movies)} movie(s) from '{filename}'.")
        except Exception as e:
            print(f"Error loading from file '{filename}': {e}")
            self.movies = []


def main():
    SAVE_FILE = "movies.txt"
    collection = MovieCollection("My favourite Collection")

    # load on start
    collection.load_from_file(SAVE_FILE)

    while True:
        print("\n===== Movie Collection Program =====")
        print("1. Add Movie")
        print("2. Remove Movie")
        print("3. Display All Movies")
        print("4. Find Movies by Title")
        print("5. Mark Movies as Watched")
        print("6. Get Movies by Genre")
        print("7. Get Top Rated Movie")
        print("8. Get Average Rating")
        print("9. Get Watched Percentage")
        print("10. Sort Movies")
        print("11. Save Now")
        print("12. Exit")
        choice = input("Enter your choice (1-12): ").strip()

        if choice == "1":
            title = input("Enter movie title: ").strip()
            director = input("Enter director name: ").strip()
            try:
                year = int(input("Enter release year: ").strip())
            except ValueError:
                print("Invalid year, using 0.")
                year = 0
            genre = input("Enter genre: ").strip()
            try:
                rating = float(input("Enter rating (0-10): ").strip())
            except ValueError:
                print("Invalid rating, using 0.0.")
                rating = 0.0
            movie = Movie(title, director, year, genre, rating)
            collection.add_movie(movie)
            collection.save_to_file(SAVE_FILE)

        elif choice == "2":
            title = input("Enter movie title to remove: ").strip()
            found = collection.find_movies(title)
            if found:
                if len(found) > 1:
                    print("Multiple matches found:")
                    for i, m in enumerate(found, 1):
                        print(f"{i}. {m}")
                    try:
                        idx = int(input("Enter number to remove: ").strip()) - 1
                        if 0 <= idx < len(found):
                            collection.remove_movie(found[idx])
                            collection.save_to_file(SAVE_FILE)
                        else:
                            print("Invalid selection.")
                    except ValueError:
                        print("Invalid input.")
                else:
                    collection.remove_movie(found[0])
                    collection.save_to_file(SAVE_FILE)
            else:
                print("Movie not found.")

        elif choice == "3":
            collection.display_all()

        elif choice == "4":
            title = input("Enter movie title to search: ").strip()
            found = collection.find_movies(title)
            if found:
                for movie in found:
                    movie.display_info()
            else:
                print("Movie not found.")

        elif choice == "5":
            titles = input("Enter movie titles to mark as watched (comma separated): ").split(",")
            titles = [title.strip() for title in titles if title.strip()]
            collection.mark_movies_as_watched(titles)
            collection.save_to_file(SAVE_FILE)

        elif choice == "6":
            genre = input("Enter genre to filter: ").strip()
            found = collection.get_by_genre(genre)
            if found:
                for movie in found:
                    movie.display_info()
            else:
                print("No movies found in that genre.")

        elif choice == "7":
            top = collection.top_rated_movie()
            if top:
                print("Top Rated Movie:", top)
            else:
                print("No movies in the collection.")

        elif choice == "8":
            average = collection.get_average_rating()
            if average is not None:
                print(f"Average Rating: {average:.2f}/10")
            else:
                print("No movies in the collection.")

        elif choice == "9":
            percentage = collection.watched_percentage
            print(f"Watched Percentage: {percentage:.2f}%")

        elif choice == "10":
            by = input("Sort by (year/rating/title): ").lower().strip()
            collection.sort_movies(by)
            collection.save_to_file(SAVE_FILE)
            print("Movies sorted.")

        elif choice == "11":
            collection.save_to_file(SAVE_FILE)

        elif choice == "12":
            collection.save_to_file(SAVE_FILE)
            print("Exiting the program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 12.")


if __name__ == "__main__":
    main()


    
    







    
        
    
    
    
        


        
