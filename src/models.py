class Course:
    def __init__(self, title, description, instructor, duration, topics=None):
        self.title = title
        self.description = description
        self.instructor = instructor
        self.duration = duration
        self.topics = topics or []

    def __repr__(self):
        return f"<Course {self.title} by {self.instructor}>"

courses = [
    Course("Introduction to Python", "Learn the basics of Python programming.", "John Doe", "4 weeks",
           ["Variables and data types", "Control flow", "Functions", "Modules"]),
    Course("Web Development with Flask", "Build web applications using Flask.", "Jane Smith", "6 weeks",
           ["Routing", "Templates", "Forms", "Testing"]),
    Course("Data Science Fundamentals", "An introduction to data science concepts and tools.", "Alice Johnson", "8 weeks",
           ["Data wrangling", "Visualization", "Statistics", "Machine learning basics"]),
    Course("Introduction to Go", "Learn the fundamentals of the Go programming language.", "Bob Williams", "5 weeks",
           ["Syntax and types", "Structs and interfaces", "Error handling", "Goroutines and channels"]),
]


class Video:
    def __init__(self, title, youtube_id, description=""):
        self.title = title
        self.youtube_id = youtube_id
        self.description = description

    @property
    def embed_url(self):
        return f"https://www.youtube-nocookie.com/embed/{self.youtube_id}"

    def __repr__(self):
        return f"<Video {self.title}>"

# Add one entry per video. The ID is the part after "v=" in the YouTube URL:
# https://www.youtube.com/watch?v=VIDEO_ID
#     Video("Flask routing explained", "VIDEO_ID", "How URLs map to view functions."),
# Most-viewed videos from https://www.youtube.com/@coreyms, as of 2026-12-31.
videos = [
    Video("Python OOP Tutorial 1: Classes and Instances", "ZDa-Z5JzLYM",
          "Create classes and work with their instances."),
    Video("Python Tutorial for Beginners 1: Install and Setup for Mac and Windows", "YYXdXT2l-Gg",
          "Install Python and get set up on Mac or Windows."),
    Video("Python Django Tutorial: Full-Featured Web App Part 1 - Getting Started", "UmljXZIypDc",
          "Start building a full-featured web app with Django."),
    Video("Git Tutorial for Beginners: Command-Line Fundamentals", "HVsySz-h9r4",
          "Learn the basics of Git on the command line."),
    Video("Jupyter Notebook Tutorial: Introduction, Setup, and Walkthrough", "HW29067qVWk",
          "Set up Jupyter Notebook and find your way around it."),
    Video("Python Tutorial for Beginners 2: Strings - Working with Textual Data", "k9TUPpGqYTo",
          "Work with text using Python strings."),
    Video("Python Flask Tutorial: Full-Featured Web App Part 1 - Getting Started", "MwZwr5Tvyxo",
          "Start building a full-featured web app with Flask."),
    Video("Python Tutorial: if __name__ == '__main__'", "sugvnHA7ElY",
          "Understand what this common Python check does."),
    Video("Python Tutorial: File Objects - Reading and Writing to Files", "Uh2ebFW8OYM",
          "Read from and write to files in Python."),
    Video("Python OOP Tutorial 2: Class Variables", "BJ-VvGyQxho",
          "Use variables that are shared by a whole class."),
    Video("Python Tutorial for Beginners 4: Lists, Tuples, and Sets", "W8KRzm-HUcc",
          "Store collections in lists, tuples and sets."),
    Video("Python Tutorial for Beginners 5: Dictionaries - Working with Key-Value Pairs", "daefaLgNkw0",
          "Store and look up key-value pairs with dictionaries."),
]


class SocialLink:
    def __init__(self, name, url):
        self.name = name
        self.url = url

    def __repr__(self):
        return f"<SocialLink {self.name}>"


class Contact:
    def __init__(self, name="", email="", address_lines=None, social_links=None):
        self.name = name
        self.email = email
        self.address_lines = address_lines or []
        self.social_links = social_links or []

    def __repr__(self):
        return f"<Contact {self.name}>"

# Placeholders: replace these with the real contact details and profile URLs.
# Anything left empty is not shown on the contact page.
contact = Contact(
    name="Your Name",
    email="your.name@example.com",
    address_lines=["Your Street Address", "Your City, Postcode", "Your Country"],
    social_links=[
        SocialLink("LinkedIn", "https://example.com/your-linkedin"),
        SocialLink("GitHub", "https://example.com/your-github"),
        SocialLink("YouTube", "https://example.com/your-youtube"),
    ],
)
