from django.db import models

# Create your models here.
class Author(models.Model):
    authorName = models.CharField(max_length=100)
    About = models.TextField()

    def __str__(self):
        return self.authorName


class Quote(models.Model):
    quote = models.ForeignKey(Author, on_delete=models.CASCADE,related_name="Quotes")
    QuoteValues = models.TextField()

    def __str__(self):
        self.quote