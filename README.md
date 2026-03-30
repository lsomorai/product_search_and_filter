# Product Search and Filter

A Django project for searching and filtering products by description, category, and tags.

## Setup

### Prerequisites

- Python 3.8+
- pip

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd product_search_and_filter
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install django
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Create a superuser (for admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. Start the development server:
   ```bash
   python manage.py runserver
   ```

7. Populate the database via the Django admin interface at `http://127.0.0.1:8000/admin/` with:
   - At least 5 categories
   - At least 10 tags
   - At least 20 products

8. Visit `http://127.0.0.1:8000/` to use the product search and filter page.

## Assumptions

- SQLite is used as the database for simplicity.
- Django templates are used for the front-end (no additional front-end framework).
- Data is populated through the Django admin interface.

## AI Usage Attribution

AI (Claude) was used as an assistance tool during development in the following areas:

- **Project scaffolding**: Generating the initial boilerplate for `settings.py` and URL configuration. These were reviewed and modified to remove unnecessary dependencies.
- **Seed command**: AI assisted in drafting the `seed_products.py` management command. Sample product data and the `get_or_create` logic were reviewed and adjusted.
- **HTML template**: AI helped generate the initial template structure. The layout and form handling were simplified and adapted to match the project requirements.

All code was reviewed, understood, and modified to fit the project's needs.
