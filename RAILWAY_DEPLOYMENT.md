# Railway Deployment Guide

## Prerequisites
- Railway account (https://railway.app)
- GitHub repository (optional but recommended)

## Deployment Steps

### Option 1: Deploy from GitHub (Recommended)

1. Push your code to GitHub
2. Go to Railway dashboard: https://railway.app/dashboard
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Choose your repository
6. Railway will auto-detect the configuration

### Option 2: Deploy using Railway CLI

1. Install Railway CLI:
   ```bash
   npm i -g @railway/cli
   ```

2. Login to Railway:
   ```bash
   railway login
   ```

3. Initialize project:
   ```bash
   cd womens_health_app
   railway init
   ```

4. Deploy:
   ```bash
   railway up
   ```

## Environment Variables

Railway will automatically set:
- `PORT` - The port your app should listen on
- `DATABASE_URL` - PostgreSQL database URL (if you add a database)

### Optional: Add PostgreSQL Database

1. In Railway dashboard, click "New" → "Database" → "Add PostgreSQL"
2. Railway automatically sets `DATABASE_URL` environment variable
3. Your app will use PostgreSQL instead of SQLite

### Required Environment Variables

Set these in Railway dashboard under "Variables":

- `SECRET_KEY` - A secure random string for Flask sessions
  ```
  Generate with: python -c "import secrets; print(secrets.token_hex(32))"
  ```

- `FLASK_ENV` - Set to `production` for production deployment

## Files Added for Railway

- `railway.json` - Railway configuration
- `Procfile` - Process configuration
- `runtime.txt` - Python version specification
- `.railwayignore` - Files to exclude from deployment

## Configuration Changes

1. **Database URL handling** - Automatically converts Railway's `postgres://` to `postgresql://`
2. **Port binding** - Uses `PORT` environment variable from Railway
3. **Gunicorn** - Production WSGI server added to requirements
4. **PostgreSQL support** - Added `psycopg2-binary` for PostgreSQL connections

## Post-Deployment

1. Your app will be available at: `https://your-app-name.up.railway.app`
2. Database tables are created automatically on first run
3. Monitor logs in Railway dashboard

## Local Testing with Production Settings

```bash
# Set environment variables
export FLASK_ENV=production
export SECRET_KEY=your-secret-key-here
export PORT=5000

# Run with gunicorn (like Railway does)
gunicorn run:app --bind 0.0.0.0:5000
```

## Troubleshooting

### Database Connection Issues
- Ensure PostgreSQL service is added in Railway
- Check `DATABASE_URL` is set correctly
- Verify `psycopg2-binary` is in requirements.txt

### Port Binding Issues
- Railway sets `PORT` automatically
- App reads from `os.environ.get('PORT', 5000)`

### Static Files Not Loading
- Ensure static files are in `app/static/`
- Check file paths are relative

## Scaling

Railway automatically handles:
- HTTPS certificates
- Load balancing
- Auto-scaling based on traffic

## Cost

- Free tier available with limitations
- Pay-as-you-go for production apps
- PostgreSQL database included in usage-based pricing
