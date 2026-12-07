
# Single-stage Docker build with non-root user

FROM python:3.12-slim

WORKDIR /app

# Create non-root user
RUN useradd -m -u 10001 appuser

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .
COPY templates/ templates/

# Give application directory ownership to appuser
RUN chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

EXPOSE 5000

CMD ["python", "app.py"]


