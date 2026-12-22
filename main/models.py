from urllib.parse import parse_qs , urlparse
from django.contrib.auth.models import User
from django.db import models


LEVELS = [
    ('beginner','Beginner'),
    ('intermediate','Intermediate'),
    ('advance','Advance')
]

CATEGORIES = [
    ('foreign','Foreign'),
    ('local','Local'),
]


class Language(models.Model):
    name = models.CharField(max_length=50)
    native_name = models.CharField(max_length=50, blank=True)
    category = models.CharField(max_length=50 , choices=CATEGORIES)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name



class Course(models.Model):
    language = models.ForeignKey(Language, on_delete= models.CASCADE , related_name='courses')
    title = models.CharField(max_length=50)
    taught_in = models.CharField(max_length=50 , default='English')
    level = models.CharField(max_length=50, choices=LEVELS ,default='begineer')
    description = models.TextField()

    def __str__(self):
        return self.title



class Lesson(models.Model):

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=200)
    content = models.TextField()
    video_url = models.URLField(blank=True, help_text="YouTube link (unlisted is fine)")
    video_file = models.FileField(upload_to="videos/", blank=True)
    order = models.PositiveIntegerField(default=0)


    class Meta:
        ordering = ["order"]

    def __str__(self):
        return f"{self.course.title}: {self.title}"

    @property
    def embed_url(self):
        if not self.video_url:
            return ""
        u = urlparse(self.video_url)
        vid = ""
        if "youtu.be" in u.netloc:
            vid = u.path.lstrip("/")
        elif "youtube.com" in u.netloc:
            if u.path.startswith("/embed/"):
                vid = u.path.split("/")[2]
            else:
                vid = parse_qs(u.query).get("v", [""])[0]
        return f"https://www.youtube.com/embed/{vid}" if vid else ""



class Word(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="words")
    word = models.CharField(max_length=100)
    romanized = models.CharField(max_length=100, blank=True)
    translation = models.CharField(max_length=100)
    example = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.word} = {self.translation}"



class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("student", "course")



class ChatMessage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    role = models.CharField(max_length=10)  # "user" or "assistant"
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)