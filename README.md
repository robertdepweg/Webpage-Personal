# Assignment 1 - Static Web Site In Django

## Author

Robert Depweg

## Description

Create a Django Web Application with a few static pages about yourself using Bootstrap for styling. There will be three pages in total that are all using Class-Based Views and extend a base template. Once created, you will add testing to make sure all pages work and then prep it for hosting on Heroku.

The first page will be an informal resume like page about yourself. This should be the main default page when first visiting the site. I'm not looking for a resume, but more like an introduction to yourself. Frame it in a professional manner though. Think of it as a supplemental thing that you could use when applying for a job. If you want some inspiration, you can take a look at mine at: https://barnesbrothers.net though mine includes essentially all three of these separate pages in a single one.

The next page will be a projects page listing the various programming projects you have worked on. More than likely this will be class assignments you have done thus far. The point though is to showcase what you are capable of. Since we haven't seen how to do static asset loading like images yet, you obviously won't be able to include any images (unless you want to figure that out or they are already hosted somewhere on the internet for easy loading). We will cover that in a later chapter, but for now, using just text is okay. If you were smart though, you would design the page in such a way so that when we learn how to add images, you could make a quick update to this assignment to include images and have a professional site about yourself.

The last page will be a contact page on how to get in contact with you. This could include links to your LinkedIn, Github, and other platforms that are relevant. In addition, it ought to have the standard contact information so that potential employers can reach you. In the sample I linked above, I included a form. You do not need to do this.

All 3 pages should extend from a base template that contains all of the parts of the site that do not change from page to page. This includes all of the standard HTML boilerplate code. EX: `<html>`, `<head>`, `<body>` tags. Some of this will be handled for you if you follow my video about using Bootstrap and use one of the Bootstrap example sites as a starting place. If however you plan to do your own thing, be sure that you have the boilerplate in the base template.

I am not expecting that your site will look like mine, but I am expecting that you will use Bootstrap. My site uses custom CSS, so, I find it unlikely that you could make it look like mine even if you wanted it to since we don't know how to load our own CSS and JS files yet. Below there are links to Bootstrap documentation that should come in handy.

Tests for the site should be similar to the ones we wrote in class. I am expecting 4 per page for a total of 12. Just like what we did in the in-class.

Add required files and settings for publishing the site on Heroku. Fully hosting is worth extra credit. If doing so, submit the URL for the site to Canvas as the submission for this assignment. Regardless of extra credit, have your most recent commit pushed up to GitHub.

Ensure that you have a `requirements.txt` file with your required packages. I will not grade the assignment if I can't restore the packages easily!

The program should allow the following functionality:

1. Created Django Project and App for static pages.
2. Base template that other templates will extend from.
3. Three Urls/Views/Templates for site. Views must be Class-Based.
   1. Home route with an index page that is about yourself. Informal Resume.
   2. A page with projects you have worked on.
   3. A page with contact information.
4. Basic Bootstrap styling.
5. 4 Tests for each page. (12 in total) To ensure loading of pages works. For each page test:
   1. URL exists at correct location.
   2. URL available by name.
   3. Template name is correct.
   4. Template content is correct.
6. Files and Settings correct for publishing to Heroku.
7. Ensure `requirements.txt` is included in your project.
8. If doing Extra Credit, URL submitted to Canvas as Assignment Submission.

### Documentation
Documentation should include the following for this, and all future assignments:
* Comments at the top of each file that you add source code to with the following:
  * Your Name
  * Class
  * Date
* A comment after the definition of each method describing what it does. Use the """ (triple quote) doc string method for the comment.
* Comments in the rest of the code where it isn't obvious what is going on. (I prefer above the line comments vs at the end of the line because who likes to horizontally scroll, but either will work)

### Bootstrap
I would like you to use Bootstrap, the following links may be useful creating your pages.
It provides a few Examples using Bootstrap that could be tailored to this application.
You may not need every single part of the example, but you could view the source and use the parts that make sense for your site. Even just the act of loading Bootstrap will give you an improvement over the default browser styling.
Since we haven't covered how to load our own CSS yet, this will be your best option to make it look reasonable.

https://getbootstrap.com/docs/5.3/examples/sticky-footer-navbar/

and / or

https://getbootstrap.com/docs/5.3/examples/jumbotron/

If you do not like that template, you can see all available examples here:

https://getbootstrap.com/docs/5.3/examples/

In addition, you can find the documentation for Bootstrap here:

https://getbootstrap.com/docs/5.3/getting-started/introduction/

You will need load Bootstrap via a CDN link since we don't know how to manually add static files yet.
This means having lines similar to the following in your base template. For the most up-to-date cdn lines you should consult the Bootstrap documentation.

```html
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.7/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-LN+7fdVzj6u52u30Kp6M/trliBMCMKTyK833zpbD+pXdCLuTusPj697FH4R/5mcr" crossorigin="anonymous">

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.7/dist/js/bootstrap.bundle.min.js" integrity="sha384-ndDqU0Gzau9qJ1lfW4pNLlhNTkCfHzAVBReH9diLvGRem5+R9g2FzA8ZGN954O5Q" crossorigin="anonymous"></script>
```

### Notes
> [!IMPORTANT]
> * All Views must be Class-Based Views. Function-Based views will not be graded.
> * All Templates should be in a `templates` directory in the root of the project. Templates in any other location will not be graded.
> * Ensure that you have a `requirements.txt` file with your required packages. I will not grade the assignment if I can't restore the packages easily!
> * Your number of commits should be similar to the number we did with the in-class work or more. You need to show me your progression through the development process of your assignment. Submitting an assignment with only 1 or 2 commits does not do this. You need more. Failure to have enough commits will result in a "zero".
> * Assignment work should be similar to the work we did with the in-class work. If a submitted assignment is wildly different than the in-class work and no references to resources that were used are provided via this README file, I will assume that you did not write the code yourself and instead stole it from somewhere without giving credit. Which will result in a "zero". Even if you plan to use outside references and list them in this README, be sure you are not plagiarizing anyone's work. See the syllabus for more information.

## Grading
| Feature                                  | Points |
|------------------------------------------|--------|
| Create Django Project and App            |    10  |
| Base Template                            |    10  |
| Home Url/View/Template                   |    15  |
| Projects URL/View/Template               |    15  |
| Contact URL/View/Template                |    15  |
| Bootstrap Styling                        |    10  |
| Automated Tests                          |    10  |
| Heroku Deployment Files and Settings     |     5  |
| Documentation                            |     5  |
| Readme                                   |     5  |
| **Total**                                | **100**|
| **Extra Credit** Full Heroku Deployment  |   **5**|

## Outside Resources Used

https://getbootstrap.com/docs/4.0/components/navbar/
https://docs.djangoproject.com/en/5.2/howto/static-files/

## Known Problems, Issues, And/Or Errors in the Program

I had to comment the images out, as I couldn't get them to load properly.
