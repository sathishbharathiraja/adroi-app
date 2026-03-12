const express = require('express');
const cors = require('cors');

const app = express();
const PORT = 8004;

// CORS
app.use(cors({
  origin: ['http://localhost:5173', 'http://127.0.0.1:64566'],
  credentials: true
}));

app.use(express.json());

// Routes
app.get('/', (req, res) => {
  res.json({ message: 'AdROI Backend is running' });
});

app.get('/api/dashboard', (req, res) => {
  res.json({
    total_campaigns: 5,
    active_campaigns: 3,
    total_spend: 2500,
    total_revenue: 8500,
    avg_roi: 240
  });
});

app.get('/api/campaigns/:user_id', (req, res) => {
  res.json([
    {
      id: 1,
      name: 'Summer Sale Campaign',
      keyword: 'running shoes',
      product_price: 120,
      budget: 500,
      target_cvr: 0.04,
      predicted_cpc: 2.5,
      predicted_ctr: 0.05,
      status: 'active'
    }
  ]);
});

app.get('/api/keywords', (req, res) => {
  res.json([
    {
      keyword: 'running shoes',
      predicted_cpc: 2.5,
      predicted_ctr: 0.05,
      search_volume: 12000,
      competition: 'medium',
      search_intent: 'commercial',
      quality_score: 8
    }
  ]);
});

app.get('/api/pending-ads', (req, res) => {
  res.json([
    {
      id: 1,
      headline: 'Best Running Shoes 2024',
      description: 'Shop our collection of premium running shoes',
      status: 'pending',
      created_at: '2024-01-15T10:30:00Z'
    }
  ]);
});

app.get('/api/reports/:user_id', (req, res) => {
  res.json([
    {
      id: 1,
      campaign_name: 'Summer Sale Campaign',
      date: '2024-01-15',
      impressions: 10000,
      clicks: 500,
      conversions: 25,
      spend: 250,
      revenue: 850,
      roi: 240
    }
  ]);
});

// SEO Automation endpoints
app.post('/api/seo/site-analysis', (req, res) => {
  res.json({
    website_url: req.body.website_url,
    site_intent: 'e-commerce',
    primary_keywords: ['running shoes', 'athletic footwear', 'sports shoes'],
    content_gaps: ['running shoe reviews', 'best running shoes 2024'],
    recommended_strategy: 'Focus on product reviews and comparisons'
  });
});

app.post('/api/seo/automation-package', (req, res) => {
  res.json({
    search_ads: [
      {
        headline: 'Best Running Shoes 2024',
        description: 'Shop premium running shoes with free shipping',
        seo_score: 85
      }
    ],
    meta_tags: {
      title: 'Best Running Shoes 2024 - Premium Athletic Footwear',
      description: 'Discover the best running shoes for 2024. Premium athletic footwear with free shipping and returns.',
      seo_score: 82
    },
    keywords: [
      {
        keyword: 'running shoes',
        seo_score: 88,
        search_volume: 12000,
        competition: 'medium'
      }
    ],
    overall_score: 85
  });
});

app.listen(PORT, () => {
  console.log('AdROI Backend started successfully!');
  console.log(`Server running at: http://localhost:${PORT}`);
  console.log('Frontend can now connect without errors');
});

module.exports = app;
