FROM php:8.0-apache

# Install dependencies
RUN apt-get update && apt-get install -y \
    libcurl4-openssl-dev \
    curl \
    && docker-php-ext-install curl \
    && apt-get clean

# Enable Apache modules
RUN a2enmod rewrite

# Copy frontend files
COPY . /var/www/html/

# Set permissions
RUN chown -R www-data:www-data /var/www/html/

# Update config.php to use correct API URL in Docker environment
RUN sed -i 's|http://localhost:5000|http://backend:5000|g' /var/www/html/config.php

# Expose port 80
EXPOSE 80

# Start Apache
CMD ["apache2-foreground"]
