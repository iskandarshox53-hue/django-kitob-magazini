from django.db import models


class AuthorModel(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name}-- {self.last_name}"

    class Meta:
        verbose_name = "Author"
        verbose_name_plural = "Authors"


class CategoryModel(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"


class BookModel(models.Model):
    title = models.CharField(max_length=255)
    img=models.ImageField(upload_to="book_images/",null=True,blank=True)
    author = models.ForeignKey(AuthorModel,on_delete=models.CASCADE)

    category = models.ForeignKey(
        CategoryModel,
        on_delete=models.CASCADE
    )

    pages = models.PositiveIntegerField()
    description = models.TextField()
    price = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Book"
        verbose_name_plural = "Books"