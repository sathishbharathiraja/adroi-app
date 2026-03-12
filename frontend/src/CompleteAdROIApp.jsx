import React, { useState, useEffect } from 'react';
import { 
  Target, BarChart3, Users, Settings, Menu, X, Search, Play, 
  TrendingUp, CheckCircle, AlertCircle, DollarSign, Eye, MousePointer, 
  ShoppingCart, Brain, Activity, User, FileText, ThumbsUp, ThumbsDown,
  Edit3, AlertTriangle, TrendingDown, PieChart, Calendar, Send, Zap, Briefcase
} from 'lucide-react';
import './production.css';

const CompleteAdROIApp = () => {
  const [activeTab, setActiveTab] = useState('dashboard');
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [user, setUser] = useState({
    user_id: 1,
    email: 'demo@adroi.com',
    company_name: 'Sathish B Enterprises'
  });
  
  // State management
  const [campaigns, setCampaigns] = useState([]);
  const [keywords, setKeywords] = useState([]);
  const [pendingAds, setPendingAds] = useState([]);
  const [dashboardData, setDashboardData] = useState(null);
  const [reports, setReports] = useState([]);
  const [seoKeywords, setSeoKeywords] = useState([]);
  const [seoAudit, setSeoAudit] = useState(null);
  const [contentGaps, setContentGaps] = useState([]);
  const [seoReport, setSeoReport] = useState(null);
  const [loading, setLoading] = useState(false);
  
  // New automation state
  const [websiteUrl, setWebsiteUrl] = useState('');
  const [automationEnabled, setAutomationEnabled] = useState(false);
  const [siteAnalysis, setSiteAnalysis] = useState(null);
  const [automationPackage, setAutomationPackage] = useState(null);
  const [seoHealth, setSeoHealth] = useState(null);
  const [error, setError] = useState('');
  
  // Real-world SEO tracking state
  const [seoProjects, setSeoProjects] = useState([]);
  const [competitorData, setCompetitorData] = useState(null);
  const [seoTracker, setSeoTracker] = useState({
    trackedKeywords: [],
    rankHistory: [],
    competitors: [],
    lastAudit: null
  });
  const [easyCampaignWizard, setEasyCampaignWizard] = useState({
    step: 1,
    businessName: '',
    website: '',
    industry: '',
    goals: [],
    budget: 500,
    autoOptimize: true
  });
  
  // SEO AGENCY Management State
  const [agencyClients, setAgencyClients] = useState([]);
  const [selectedClient, setSelectedClient] = useState(null);
  const [agencyDashboard, setAgencyDashboard] = useState({
    totalClients: 0,
    totalRevenue: 0,
    totalSpend: 0,
    avgClientROI: 0,
    activeCampaigns: 0,
    totalKeywordsManaged: 0
  });
  const [clientCPCData, setClientCPCData] = useState({});
  const [clientProfitData, setClientProfitData] = useState({});
  const [bulkOperations, setBulkOperations] = useState({
    selectedClients: [],
    operationType: '',
    status: 'idle'
  });
  const [automatedReports, setAutomatedReports] = useState([]);
  
  // Form states
  const [campaignForm, setCampaignForm] = useState({
    name: '', keyword: '', product_price: '', budget: '', target_cvr: '',
    predicted_cpc: '', predicted_ctr: ''
  });
  const [keywordForm, setKeywordForm] = useState({ product_category: '', target_audience: '' });
  const [selectedKeyword, setSelectedKeyword] = useState(null);

  // Fetch data on load (no auth required)
  useEffect(() => {
    fetchDashboardData();
    fetchCampaigns();
    fetchKeywords();
    fetchPendingAds();
    fetchReports();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const response = await fetch('http://localhost:8004/api/dashboard');
      if (response.ok) {
        const data = await response.json();
        setDashboardData(data);
      } else {
        throw new Error('Backend not available');
      }
    } catch (err) {
      console.log('Using demo dashboard data');
      setDashboardData({
        total_campaigns: 5,
        active_campaigns: 3,
        total_spend: 2500,
        total_revenue: 8500,
        avg_roi: 240
      });
    }
  };

  const fetchCampaigns = async () => {
    try {
      const response = await fetch('http://localhost:8004/api/campaigns/1');
      if (response.ok) {
        const data = await response.json();
        setCampaigns(data);
      } else {
        throw new Error('Backend not available');
      }
    } catch (err) {
      console.log('Using demo campaigns data');
      setCampaigns([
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
    }
  };

  const fetchKeywords = async () => {
    try {
      const response = await fetch('http://localhost:8004/api/keywords');
      if (response.ok) {
        const data = await response.json();
        setKeywords(data);
      } else {
        throw new Error('Backend not available');
      }
    } catch (err) {
      console.log('Using demo keywords data');
      setKeywords([
        {
          keyword: 'running shoes',
          predicted_cpc: 2.5,
          predicted_ctr: 0.05,
          search_volume: 12000,
          competition: 'medium',
          search_intent: 'commercial',
          quality_score: 8
        },
        {
          keyword: 'best running shoes',
          predicted_cpc: 3.2,
          predicted_ctr: 0.06,
          search_volume: 8500,
          competition: 'high',
          search_intent: 'commercial',
          quality_score: 9
        }
      ]);
    }
  };

  const fetchPendingAds = async () => {
    try {
      const response = await fetch('http://localhost:8004/api/pending-ads');
      if (response.ok) {
        const data = await response.json();
        setPendingAds(data);
      } else {
        throw new Error('Backend not available');
      }
    } catch (err) {
      console.log('Using demo pending ads data');
      setPendingAds([
        {
          id: 1,
          headline: 'Best Running Shoes 2024',
          description: 'Shop our collection of premium running shoes with free shipping',
          status: 'pending',
          created_at: new Date().toISOString(),
          profit_score: 85,
          predicted_cpc: 2.5,
          predicted_ctr: 0.05
        }
      ]);
    }
  };

  const fetchReports = async () => {
    try {
      const response = await fetch('http://localhost:8004/api/reports/1');
      if (response.ok) {
        const data = await response.json();
        setReports(data);
      } else {
        throw new Error('Backend not available');
      }
    } catch (err) {
      console.log('Using demo reports data');
      setReports([
        {
          id: 1,
          campaign_name: 'Summer Sale Campaign',
          date: new Date().toISOString().split('T')[0],
          impressions: 10000,
          clicks: 500,
          conversions: 25,
          spend: 250,
          revenue: 850,
          roi: 240
        }
      ]);
    }
  };

  // Keyword generation
  const generateKeywords = async () => {
    if (!keywordForm.product_category || !keywordForm.target_audience) {
      setError('Please fill in both fields');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/generate-keywords', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(keywordForm)
      });

      if (response.ok) {
        const data = await response.json();
        setKeywords(prev => [...data.keywords, ...prev]);
        setKeywordForm({ product_category: '', target_audience: '' });
      } else {
        setError('Failed to generate keywords');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const selectKeyword = async (keywordId) => {
    if (!keywordId) {
      console.error('No keyword ID provided');
      return;
    }
    
    try {
      const response = await fetch(`http://localhost:8004/api/select-keyword/${keywordId}`, {
        method: 'POST'
      });

      if (response.ok) {
        const data = await response.json();
        setSelectedKeyword(data);
        setCampaignForm(prev => ({
          ...prev,
          keyword: data.keyword,
          predicted_cpc: data.predicted_cpc,
          predicted_ctr: data.predicted_ctr
        }));
        setActiveTab('campaigns');
      }
    } catch (err) {
      setError('Failed to select keyword');
    }
  };

  // Campaign creation
  const createCampaign = async (e) => {
    e.preventDefault();
    if (!user) return;
    
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/campaigns', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: user.user_id,
          name: campaignForm.name,
          keyword: campaignForm.keyword,
          product_price: parseFloat(campaignForm.product_price),
          budget: parseFloat(campaignForm.budget),
          target_cvr: parseFloat(campaignForm.target_cvr),
          predicted_cpc: parseFloat(campaignForm.predicted_cpc) || 2.5,
          predicted_ctr: parseFloat(campaignForm.predicted_ctr) || 0.03
        })
      });

      if (response.ok) {
        const data = await response.json();
        setCampaignForm({
          name: '', keyword: '', product_price: '', budget: '', target_cvr: '',
          predicted_cpc: '', predicted_ctr: ''
        });
        setSelectedKeyword(null);
        fetchCampaigns();
        fetchDashboardData();
        setActiveTab('dashboard');
      } else {
        setError('Failed to create campaign');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  // Ad generation and approval
  const generateAds = async (campaignId) => {
    try {
      const response = await fetch(`http://localhost:8004/api/generate-ads/${campaignId}`, {
        method: 'POST'
      });

      if (response.ok) {
        fetchPendingAds();
        alert('Cost-aware ads generated!');
      }
    } catch (err) {
      setError('Failed to generate ads');
    }
  };

  const approveAd = async (adId, approved, rating = null, feedback = null) => {
    try {
      const response = await fetch('http://localhost:8004/api/approve-ad', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ad_id: adId, approved, rating, feedback })
      });

      if (response.ok) {
        fetchPendingAds();
      }
    } catch (err) {
      setError('Failed to approve ad');
    }
  };

  const publishAd = async (adId) => {
    try {
      const response = await fetch(`http://localhost:8004/api/publish-ad/${adId}`, {
        method: 'POST'
      });

      if (response.ok) {
        const data = await response.json();
        alert(`Ad published successfully! Campaign: ${data.campaign}`);
        fetchPendingAds(); // Refresh the list
      } else {
        setError('Failed to publish ad');
      }
    } catch (err) {
      setError('Network error');
    }
  };

  // SEO Functions
  const generateSeoKeywords = async () => {
    if (!keywordForm.product_category || !keywordForm.target_audience) {
      setError('Please fill in both fields for SEO keywords');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/seo/keywords', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(keywordForm)
      });

      if (response.ok) {
        const data = await response.json();
        setSeoKeywords(data.keywords);
      } else {
        setError('Failed to generate SEO keywords');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const runSeoAudit = async () => {
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/seo/audit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url: 'https://yourwebsite.com' })
      });

      if (response.ok) {
        const data = await response.json();
        setSeoAudit(data);
      } else {
        setError('Failed to run SEO audit');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const analyzeContentGaps = async () => {
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/seo/content-gaps', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ existing_content: ['blog post about marketing', 'landing page for tools'] })
      });

      if (response.ok) {
        const data = await response.json();
        setContentGaps(data.content_gaps);
      } else {
        setError('Failed to analyze content gaps');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const generateSeoReport = async () => {
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/seo/report', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ website_url: 'https://yourwebsite.com' })
      });

      if (response.ok) {
        const data = await response.json();
        setSeoReport(data);
      } else {
        setError('Failed to generate SEO report');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  // Real-world SEO tracking functions
  const addSeoProject = (project) => {
    const newProject = {
      id: Date.now(),
      name: project.businessName || 'New SEO Project',
      website: project.website || '',
      industry: project.industry || 'General',
      status: 'active',
      createdAt: new Date().toISOString(),
      keywords: [],
      competitors: [],
      lastAudit: null,
      rankImprovements: 0,
      totalKeywordsTracked: 0,
      avgPosition: 0
    };
    setSeoProjects([...seoProjects, newProject]);
    return newProject;
  };

  const startEasyCampaignWizard = () => {
    setEasyCampaignWizard({
      step: 1,
      businessName: '',
      website: '',
      industry: '',
      goals: [],
      budget: 500,
      autoOptimize: true
    });
  };

  const completeEasyCampaign = async () => {
    setLoading(true);
    
    // Create the SEO project
    const newProject = addSeoProject(easyCampaignWizard);
    
    // Auto-generate campaign based on wizard data
    const generatedCampaign = {
      id: Date.now(),
      name: `${easyCampaignWizard.businessName} - SEO Campaign`,
      keyword: easyCampaignWizard.industry || 'business services',
      product_price: 100,
      budget: easyCampaignWizard.budget,
      target_cvr: 0.04,
      predicted_cpc: 2.5,
      predicted_ctr: 0.05,
      status: 'active',
      autoOptimized: easyCampaignWizard.autoOptimize,
      goals: easyCampaignWizard.goals,
      projectId: newProject.id
    };
    
    // Add to campaigns
    setCampaigns([...campaigns, generatedCampaign]);
    
    // If auto-optimize is enabled, run automation
    if (easyCampaignWizard.autoOptimize) {
      await analyzeSiteForEasyCampaign(easyCampaignWizard.website);
    }
    
    setLoading(false);
    alert(`🎉 SEO Campaign created successfully for ${easyCampaignWizard.businessName}!`);
    
    // Reset wizard
    setEasyCampaignWizard({
      step: 1,
      businessName: '',
      website: '',
      industry: '',
      goals: [],
      budget: 500,
      autoOptimize: true
    });
  };

  const analyzeSiteForEasyCampaign = async (url) => {
    if (!url) return;
    
    try {
      // Demo analysis for easy campaign
      const demoAnalysis = {
        website_url: url,
        site_intent: 'business',
        primary_keywords: [
          `${easyCampaignWizard.industry} services`,
          `best ${easyCampaignWizard.industry}`,
          `${easyCampaignWizard.businessName}`,
          `${easyCampaignWizard.industry} company`
        ],
        content_gaps: [
          'Service pages need optimization',
          'Missing blog content',
          'No FAQ section'
        ],
        recommended_strategy: `Focus on ${easyCampaignWizard.industry} keywords and create service-specific landing pages`,
        seo_score: 72,
        traffic_potential: '+150% in 3 months'
      };
      
      setSiteAnalysis(demoAnalysis);
      
      // Also generate automation package
      const demoPackage = {
        search_ads: [
          {
            headline: `Best ${easyCampaignWizard.industry} Services`,
            description: `Professional ${easyCampaignWizard.industry} solutions by ${easyCampaignWizard.businessName}`,
            seo_score: 85
          },
          {
            headline: `${easyCampaignWizard.businessName} - ${easyCampaignWizard.industry}`,
            description: 'Expert services with proven results',
            seo_score: 82
          },
          {
            headline: `Top Rated ${easyCampaignWizard.industry}`,
            description: 'Get started today with our expert team',
            seo_score: 80
          }
        ],
        meta_tags: {
          title: `${easyCampaignWizard.businessName} | Professional ${easyCampaignWizard.industry} Services`,
          description: `Leading ${easyCampaignWizard.industry} company providing expert solutions. Contact ${easyCampaignWizard.businessName} for professional services.`,
          seo_score: 88
        },
        keywords: demoAnalysis.primary_keywords.map((kw, idx) => ({
          keyword: kw,
          seo_score: 85 - (idx * 3),
          search_volume: 5000 - (idx * 800),
          competition: idx === 0 ? 'high' : 'medium',
          cpc: 3.5 - (idx * 0.5),
          intent: 'commercial'
        })),
        overall_score: 85
      };
      
      setAutomationPackage(demoPackage);
      
    } catch (err) {
      console.error('Easy campaign analysis failed:', err);
    }
  };

  const trackCompetitor = (competitorUrl) => {
    const newCompetitor = {
      id: Date.now(),
      url: competitorUrl,
      addedAt: new Date().toISOString(),
      metrics: {
        domainAuthority: Math.floor(Math.random() * 40) + 20,
        backlinks: Math.floor(Math.random() * 10000),
        topKeywords: ['service', 'solutions', 'best'],
        estimatedTraffic: Math.floor(Math.random() * 50000)
      }
    };
    
    setSeoTracker({
      ...seoTracker,
      competitors: [...seoTracker.competitors, newCompetitor]
    });
    
    setCompetitorData(newCompetitor);
  };

  const generateMonthlyReport = (projectId) => {
    const project = seoProjects.find(p => p.id === projectId);
    if (!project) return null;
    
    return {
      projectName: project.name,
      month: new Date().toLocaleString('default', { month: 'long', year: 'numeric' }),
      summary: {
        keywordsTracked: project.totalKeywordsTracked || 12,
        avgPosition: project.avgPosition || 15.5,
        positionChange: -2.3, // Improved
        organicTraffic: '+23%',
        newBacklinks: 15,
        contentPublished: 4
      },
      topPerformers: [
        { keyword: `${project.industry} services`, position: 3, change: '+5' },
        { keyword: `best ${project.industry}`, position: 5, change: '+3' },
        { keyword: project.name, position: 1, change: '0' }
      ],
      recommendations: [
        'Increase content publishing frequency',
        'Target long-tail keywords',
        'Improve page load speed',
        'Build more quality backlinks'
      ]
    };
  };

  // New automation functions
  const analyzeSite = async () => {
    if (!websiteUrl) {
      setError('Please enter a website URL');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/seo/site-analysis', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ website_url: websiteUrl })
      });

      if (response.ok) {
        const data = await response.json();
        setSiteAnalysis(data);
      } else {
        setError('Failed to analyze website');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const generateAutomationPackage = async () => {
    if (!websiteUrl) {
      setError('Please enter a website URL');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/seo/automation-package', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ 
          website_url: websiteUrl,
          automation_level: automationEnabled ? 'full' : 'basic'
        })
      });

      if (response.ok) {
        const data = await response.json();
        setAutomationPackage(data);
        
        // If automation is enabled, go straight to approval
        if (automationEnabled && data.optimization_scores) {
          const approvedItems = data.optimization_scores.filter(item => item.approved);
          if (approvedItems.length > 0) {
            alert(`Generated ${approvedItems.length} optimized items ready for approval!`);
          }
        }
      } else {
        setError('Failed to generate automation package');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const checkSeoHealth = async () => {
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/seo/health-check', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' }
      });

      if (response.ok) {
        const data = await response.json();
        setSeoHealth(data);
      } else {
        setError('Failed to check SEO health');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const calculateOptimizationScore = async (contentType, content) => {
    setLoading(true);
    setError('');

    try {
      const response = await fetch('http://localhost:8004/api/seo/optimization-score', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ content_type, content })
      });

      if (response.ok) {
        const data = await response.json();
        console.log('Optimization score:', data);
      } else {
        setError('Failed to calculate optimization score');
      }
    } catch (err) {
      setError('Network error');
    } finally {
      setLoading(false);
    }
  };

  const editAd = async (adId, newHeadline, newDescription, newCta) => {
    try {
      const response = await fetch(`http://localhost:8004/api/edit-ad/${adId}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ headline: newHeadline, description: newDescription, cta: newCta })
      });

      if (response.ok) {
        const data = await response.json();
        alert(`Ad edited! New predicted CPC: $${data.new_predicted_cpc}`);
        fetchPendingAds();
      }
    } catch (err) {
      setError('Failed to edit ad');
    }
  };

  // Traffic simulation
  const simulateTraffic = async (campaignId) => {
    try {
      const response = await fetch(`http://localhost:8004/api/simulate-traffic/${campaignId}`, {
        method: 'POST'
      });

      if (response.ok) {
        const data = await response.json();
        if (data.error) {
          alert(data.error);
        } else {
          fetchDashboardData();
          alert(`Simulation complete! ROAS: ${data.simulation.roas}x, Profit: $${data.simulation.net_profit}`);
        }
      }
    } catch (err) {
      setError('Failed to simulate traffic');
    }
  };

  // Navigation items
  const navigation = user ? [
    { id: 'dashboard', name: 'Strategic Dashboard', icon: BarChart3 },
    { id: 'keywords', name: 'Keyword Research Lab', icon: Search },
    { id: 'seo', name: 'SEO Automation', icon: TrendingUp },
    { id: 'agency', name: 'SEO Agency Management', icon: Briefcase },
    { id: 'campaigns', name: 'Campaign Command', icon: Target },
    { id: 'approval', name: 'Ad Approval Workspace', icon: Users },
    { id: 'reports', name: 'Performance Reports', icon: FileText },
    { id: 'settings', name: 'Settings', icon: Settings },
  ] : [];

  // SEO Agency Management Functions
  const addAgencyClient = (clientData) => {
    const newClient = {
      id: Date.now(),
      name: clientData.businessName || 'New Client',
      website: clientData.website || '',
      industry: clientData.industry || 'General',
      email: clientData.email || '',
      phone: clientData.phone || '',
      monthlyBudget: clientData.budget || 1000,
      status: 'active',
      createdAt: new Date().toISOString(),
      campaigns: [],
      keywords: [],
      cpcHistory: [],
      profitHistory: [],
      lastReport: null,
      autoOptimize: true
    };
    
    setAgencyClients([...agencyClients, newClient]);
    updateAgencyDashboard();
    return newClient;
  };

  const updateAgencyDashboard = () => {
    const totalRevenue = agencyClients.reduce((sum, client) => sum + (client.monthlyBudget || 0), 0);
    const totalSpend = agencyClients.reduce((sum, client) => {
      return sum + client.campaigns.reduce((cSum, camp) => cSum + (camp.budget || 0), 0);
    }, 0);
    const avgROI = agencyClients.length > 0 
      ? agencyClients.reduce((sum, client) => sum + (client.avgROI || 240), 0) / agencyClients.length 
      : 0;
    
    setAgencyDashboard({
      totalClients: agencyClients.length,
      totalRevenue,
      totalSpend,
      avgClientROI: Math.round(avgROI),
      activeCampaigns: agencyClients.reduce((sum, c) => sum + c.campaigns.length, 0),
      totalKeywordsManaged: agencyClients.reduce((sum, c) => sum + (c.keywords?.length || 0), 0)
    });
  };

  const generateKeywordsForClient = async (clientId) => {
    const client = agencyClients.find(c => c.id === clientId);
    if (!client) return;
    
    setLoading(true);
    
    // Generate keywords based on client industry and website
    const generatedKeywords = [
      {
        keyword: `${client.industry} services`,
        searchVolume: Math.floor(Math.random() * 10000) + 1000,
        competition: 'medium',
        cpc: (Math.random() * 5 + 1).toFixed(2),
        intent: 'commercial',
        clientId: client.id
      },
      {
        keyword: `best ${client.industry}`,
        searchVolume: Math.floor(Math.random() * 8000) + 800,
        competition: 'high',
        cpc: (Math.random() * 7 + 2).toFixed(2),
        intent: 'commercial',
        clientId: client.id
      },
      {
        keyword: `${client.name} reviews`,
        searchVolume: Math.floor(Math.random() * 5000) + 500,
        competition: 'low',
        cpc: (Math.random() * 3 + 0.5).toFixed(2),
        intent: 'informational',
        clientId: client.id
      },
      {
        keyword: `${client.industry} near me`,
        searchVolume: Math.floor(Math.random() * 12000) + 2000,
        competition: 'high',
        cpc: (Math.random() * 8 + 3).toFixed(2),
        intent: 'local',
        clientId: client.id
      },
      {
        keyword: `affordable ${client.industry}`,
        searchVolume: Math.floor(Math.random() * 6000) + 600,
        competition: 'medium',
        cpc: (Math.random() * 4 + 1.5).toFixed(2),
        intent: 'commercial',
        clientId: client.id
      }
    ];
    
    // Update client with new keywords
    const updatedClients = agencyClients.map(c => {
      if (c.id === clientId) {
        return { ...c, keywords: [...(c.keywords || []), ...generatedKeywords] };
      }
      return c;
    });
    
    setAgencyClients(updatedClients);
    updateAgencyDashboard();
    setLoading(false);
    
    alert(`✅ Generated ${generatedKeywords.length} keywords for ${client.name}`);
    return generatedKeywords;
  };

  const trackClientCPC = (clientId, keyword, cpcValue) => {
    const timestamp = new Date().toISOString();
    const cpcEntry = {
      clientId,
      keyword,
      cpc: cpcValue,
      timestamp,
      date: new Date().toLocaleDateString()
    };
    
    setClientCPCData(prev => ({
      ...prev,
      [clientId]: [...(prev[clientId] || []), cpcEntry]
    }));
    
    // Also update client's CPC history
    const updatedClients = agencyClients.map(c => {
      if (c.id === clientId) {
        return { 
          ...c, 
          cpcHistory: [...(c.cpcHistory || []), cpcEntry]
        };
      }
      return c;
    });
    
    setAgencyClients(updatedClients);
  };

  const monitorClientProfit = (clientId, revenue, spend) => {
    const profit = revenue - spend;
    const roi = spend > 0 ? ((profit / spend) * 100).toFixed(0) : 0;
    
    const profitEntry = {
      clientId,
      revenue,
      spend,
      profit,
      roi,
      timestamp: new Date().toISOString(),
      date: new Date().toLocaleDateString()
    };
    
    setClientProfitData(prev => ({
      ...prev,
      [clientId]: [...(prev[clientId] || []), profitEntry]
    }));
    
    // Update client's profit history
    const updatedClients = agencyClients.map(c => {
      if (c.id === clientId) {
        return { 
          ...c, 
          profitHistory: [...(c.profitHistory || []), profitEntry],
          avgROI: roi
        };
      }
      return c;
    });
    
    setAgencyClients(updatedClients);
    updateAgencyDashboard();
  };

  const bulkGenerateKeywords = async (clientIds) => {
    setBulkOperations({
      selectedClients: clientIds,
      operationType: 'generate_keywords',
      status: 'running'
    });
    
    let totalKeywords = 0;
    for (const clientId of clientIds) {
      const keywords = await generateKeywordsForClient(clientId);
      totalKeywords += keywords.length;
    }
    
    setBulkOperations(prev => ({...prev, status: 'complete'}));
    alert(`✅ Bulk operation complete! Generated ${totalKeywords} keywords for ${clientIds.length} clients.`);
  };

  const bulkCreateCampaigns = async (clientIds, campaignTemplate) => {
    setBulkOperations({
      selectedClients: clientIds,
      operationType: 'create_campaigns',
      status: 'running'
    });
    
    let totalCampaigns = 0;
    const updatedClients = agencyClients.map(client => {
      if (clientIds.includes(client.id)) {
        const newCampaign = {
          id: Date.now() + Math.random(),
          name: campaignTemplate.name || `${client.name} - SEO Campaign`,
          keyword: campaignTemplate.keyword || client.industry,
          budget: campaignTemplate.budget || client.monthlyBudget,
          status: 'active',
          createdAt: new Date().toISOString()
        };
        totalCampaigns++;
        return {
          ...client,
          campaigns: [...(client.campaigns || []), newCampaign]
        };
      }
      return client;
    });
    
    setAgencyClients(updatedClients);
    setBulkOperations(prev => ({...prev, status: 'complete'}));
    alert(`✅ Created ${totalCampaigns} campaigns for ${clientIds.length} clients!`);
  };

  const generateClientReport = (clientId) => {
    const client = agencyClients.find(c => c.id === clientId);
    if (!client) return null;
    
    const totalKeywords = client.keywords?.length || 0;
    const totalCPC = client.cpcHistory?.reduce((sum, entry) => sum + parseFloat(entry.cpc), 0) || 0;
    const avgCPC = client.cpcHistory?.length > 0 ? (totalCPC / client.cpcHistory.length).toFixed(2) : '0.00';
    
    const totalRevenue = client.profitHistory?.reduce((sum, entry) => sum + entry.revenue, 0) || 0;
    const totalSpend = client.profitHistory?.reduce((sum, entry) => sum + entry.spend, 0) || 0;
    const totalProfit = totalRevenue - totalSpend;
    const avgROI = totalSpend > 0 ? ((totalProfit / totalSpend) * 100).toFixed(0) : 0;
    
    const report = {
      clientName: client.name,
      generatedAt: new Date().toISOString(),
      period: 'Last 30 Days',
      summary: {
        totalKeywords,
        avgCPC: `$${avgCPC}`,
        totalRevenue: `$${totalRevenue.toFixed(2)}`,
        totalSpend: `$${totalSpend.toFixed(2)}`,
        totalProfit: `$${totalProfit.toFixed(2)}`,
        avgROI: `${avgROI}%`
      },
      keywords: client.keywords || [],
      cpcTrend: client.cpcHistory?.slice(-10) || [],
      profitTrend: client.profitHistory?.slice(-10) || [],
      recommendations: [
        `Optimize ${totalKeywords} keywords for better rankings`,
        `Monitor CPC trends - current average is $${avgCPC}`,
        `ROI at ${avgROI}% - ${avgROI > 200 ? 'Excellent performance!' : 'Consider optimization'}`,
        'Continue monthly content creation'
      ]
    };
    
    setAutomatedReports(prev => [...prev, report]);
    return report;
  };

  const automateAllClientReports = () => {
    const reports = agencyClients.map(client => generateClientReport(client.id));
    alert(`✅ Generated ${reports.length} automated reports for all clients!`);
    return reports;
  };

  // Helper functions
  const getProfitColor = (profit) => {
    if (profit > 0) return 'text-green-400';
    if (profit < 0) return 'text-red-400';
    return 'text-yellow-400';
  };

  const getWarningColor = (severity) => {
    switch (severity) {
      case 'high': return 'text-red-400 bg-red-500/20 border-red-500/50';
      case 'medium': return 'text-yellow-400 bg-yellow-500/20 border-yellow-500/50';
      default: return 'text-green-400 bg-green-500/20 border-green-500/50';
    }
  };

  // ==================== RENDER FUNCTIONS ====================

  // Login Page
  const renderLogin = () => (
    <div className="min-h-screen gradient-bg flex items-center justify-center p-4">
      <div className="glass-card p-8 w-full max-w-md">
        <div className="text-center mb-8">
          <div className="w-16 h-16 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-lg flex items-center justify-center mx-auto mb-4">
            <Brain className="w-8 h-8 text-white" />
          </div>
          <h1 className="text-3xl font-bold text-white mb-2">AdROI</h1>
          <p className="text-gray-400">AI-Driven Advertising Optimization</p>
          <p className="text-gray-500 text-sm">by Sathish B</p>
        </div>

        {error && (
          <div className="mb-4 p-3 bg-red-500/20 border border-red-500/50 rounded-lg">
            <p className="text-red-300 text-sm">{error}</p>
          </div>
        )}

        <form onSubmit={handleLogin} className="space-y-4">
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Email</label>
            <input
              type="email"
              value={loginForm.email}
              onChange={(e) => setLoginForm({...loginForm, email: e.target.value})}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="demo@company.com"
              required
            />
          </div>
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Password</label>
            <input
              type="password"
              value={loginForm.password}
              onChange={(e) => setLoginForm({...loginForm, password: e.target.value})}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="••••••••"
              required
            />
          </div>
          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition-all duration-200 disabled:opacity-50"
          >
            {loading ? 'Signing in...' : 'Sign In'}
          </button>
        </form>

        <div className="mt-6 text-center">
          <p className="text-gray-400 text-sm">
            Don't have an account?{' '}
            <button 
              onClick={() => setActiveTab('register')} 
              className="text-blue-400 hover:text-blue-300"
            >
              Register
            </button>
          </p>
        </div>
      </div>
    </div>
  );

  // Register Page
  const renderRegister = () => (
    <div className="min-h-screen gradient-bg flex items-center justify-center p-4">
      <div className="glass-card p-8 w-full max-w-md">
        <div className="text-center mb-8">
          <div className="w-16 h-16 bg-gradient-to-r from-blue-500 to-cyan-500 rounded-lg flex items-center justify-center mx-auto mb-4">
            <User className="w-8 h-8 text-white" />
          </div>
          <h1 className="text-3xl font-bold text-white mb-2">Create Account</h1>
          <p className="text-gray-400">Join AdROI Platform</p>
        </div>

        {error && (
          <div className="mb-4 p-3 bg-red-500/20 border border-red-500/50 rounded-lg">
            <p className="text-red-300 text-sm">{error}</p>
          </div>
        )}

        <form onSubmit={handleRegister} className="space-y-4">
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Company Name</label>
            <input
              type="text"
              value={registerForm.company_name}
              onChange={(e) => setRegisterForm({...registerForm, company_name: e.target.value})}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="Your Company"
              required
            />
          </div>
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Email</label>
            <input
              type="email"
              value={registerForm.email}
              onChange={(e) => setRegisterForm({...registerForm, email: e.target.value})}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="you@company.com"
              required
            />
          </div>
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Password</label>
            <input
              type="password"
              value={registerForm.password}
              onChange={(e) => setRegisterForm({...registerForm, password: e.target.value})}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="••••••••"
              required
            />
          </div>
          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition-all duration-200 disabled:opacity-50"
          >
            {loading ? 'Creating Account...' : 'Create Account'}
          </button>
        </form>

        <div className="mt-6 text-center">
          <p className="text-gray-400 text-sm">
            Already have an account?{' '}
            <button 
              onClick={() => setActiveTab('login')} 
              className="text-blue-400 hover:text-blue-300"
            >
              Sign In
            </button>
          </p>
        </div>
      </div>
    </div>
  );

  // Dashboard Page
  const renderDashboard = () => (
    <div className="space-y-6">
      {dashboardData && (
        <>
          {/* Key Metrics */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <DollarSign className="w-8 h-8 text-green-400" />
                <span className="text-2xl font-bold text-white">${(dashboardData.historical_stats?.total_revenue || 0).toFixed(2)}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Revenue</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <TrendingUp className="w-8 h-8 text-red-400" />
                <span className="text-2xl font-bold text-white">${(dashboardData.historical_stats?.total_spend || 0).toFixed(2)}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Cost</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <Activity className="w-8 h-8 text-blue-400" />
                <span className={`text-2xl font-bold ${getProfitColor((dashboardData.historical_stats?.total_revenue || 0) - (dashboardData.historical_stats?.total_spend || 0))}`}>
                  ${((dashboardData.historical_stats?.total_revenue || 0) - (dashboardData.historical_stats?.total_spend || 0)).toFixed(2)}
                </span>
              </div>
              <p className="text-gray-300 text-sm">Net Profit</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <PieChart className="w-8 h-8 text-yellow-400" />
                <span className="text-2xl font-bold text-white">{(dashboardData.historical_stats?.avg_roi || 0).toFixed(2)}x</span>
              </div>
              <p className="text-gray-300 text-sm">Average ROAS</p>
            </div>
          </div>

          {/* Live Counters */}
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <Eye className="w-8 h-8 text-purple-400" />
                <span className="text-2xl font-bold text-white">{(dashboardData.ai_metrics?.total_ads_generated || 0).toLocaleString()}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Ads Generated</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <MousePointer className="w-8 h-8 text-cyan-400" />
                <span className="text-2xl font-bold text-white">{(dashboardData.ai_metrics?.total_ads_generated || 0).toLocaleString()}</span>
              </div>
              <p className="text-gray-300 text-sm">Total Clicks</p>
            </div>

            <div className="glass-card p-6">
              <div className="flex items-center justify-between mb-4">
                <ShoppingCart className="w-8 h-8 text-pink-400" />
                <span className="text-2xl font-bold text-white">{(dashboardData.ai_metrics?.approval_rate || 0).toFixed(2)}%</span>
              </div>
              <p className="text-gray-300 text-sm">Approval Rate</p>
            </div>
          </div>

          {/* Revenue vs Spend Trend */}
          <div className="glass-card p-6">
            <h3 className="text-xl font-bold text-white mb-4">Revenue vs Spend Analysis</h3>
            <div className="space-y-4">
              {dashboardData.performance_chart?.map((item, index) => (
                <div key={index} className="bg-white/5 rounded-lg p-4 border border-white/10">
                  <div className="flex items-center justify-between mb-2">
                    <h4 className="text-white font-semibold">{item.day}</h4>
                    <span className={`text-sm font-medium ${getProfitColor(item.revenue - item.spend)}`}>
                      {item.revenue > item.spend ? '🟢 PROFIT' : '🔴 LOSS'}
                    </span>
                  </div>
                  <div className="grid grid-cols-2 gap-4 text-sm">
                    <div>
                      <span className="text-gray-400">Revenue: </span>
                      <span className="text-green-400 font-semibold">${item.revenue.toFixed(2)}</span>
                    </div>
                    <div>
                      <span className="text-gray-400">Spend: </span>
                      <span className="text-red-400 font-semibold">${item.spend.toFixed(2)}</span>
                    </div>
                  </div>
                </div>
              )) || <p className="text-gray-400">No performance data available</p>}
            </div>
          </div>
        </>
      )}
    </div>
  );

  // Keywords Research Lab
  const renderKeywords = () => (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold text-white mb-6">AI-Driven Keyword Research Lab</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-6">
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Product Category</label>
            <input
              type="text"
              value={keywordForm.product_category}
              onChange={(e) => setKeywordForm({ ...keywordForm, product_category: e.target.value })}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="e.g., running shoes, coffee machine, laptop"
            />
          </div>
          <div>
            <label className="block text-gray-300 text-sm font-medium mb-2">Target Audience</label>
            <input
              type="text"
              value={keywordForm.target_audience}
              onChange={(e) => setKeywordForm({ ...keywordForm, target_audience: e.target.value })}
              className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="e.g., athletes, small businesses, students"
            />
          </div>
        </div>

        <button
          onClick={generateKeywords}
          disabled={loading}
          className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition-all duration-200 disabled:opacity-50"
        >
          {loading ? 'Analyzing Search Intent...' : 'Generate 50+ High-Intent Keywords with AI'}
        </button>
      </div>

      <div className="glass-card p-6">
        <h3 className="text-xl font-bold text-white mb-4">Generated Keywords with AI Predictions</h3>
        <div className="space-y-4">
          {keywords.map((keyword, index) => (
            <div key={`keyword-${keyword.id || index}`} className="keyword-card">
              <div className="flex items-center justify-between mb-4">
                <div className="flex-1">
                  <h4 className="text-white font-semibold text-lg">{keyword.keyword}</h4>
                  <span className={`intent-badge intent-${keyword.search_intent}`}>
                    {keyword.search_intent} intent
                  </span>
                </div>
                <button
                  onClick={() => selectKeyword(keyword.id)}
                  className="bg-green-500 hover:bg-green-600 text-white px-4 py-2 rounded text-sm transition-colors"
                >
                  Select for Campaign
                </button>
              </div>
              
              {/* Enhanced Metrics Grid */}
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
                <div className="keyword-metric">
                  <p className="keyword-metric-value text-blue-400">${keyword.predicted_cpc}</p>
                  <p className="keyword-metric-label">AI Predicted CPC</p>
                </div>
                <div className="keyword-metric">
                  <p className="keyword-metric-value text-green-400">{(keyword.conversion_probability * 100).toFixed(2)}%</p>
                  <p className="keyword-metric-label">Conversion Rate</p>
                </div>
                <div className="keyword-metric">
                  <p className="keyword-metric-value text-yellow-400">{keyword.profit_optimization_score}/100</p>
                  <p className="keyword-metric-label">Profit Score</p>
                </div>
                <div className="keyword-metric">
                  <p className="keyword-metric-value text-white">{keyword.quality_score}/1.0</p>
                  <p className="keyword-metric-label">Quality Score</p>
                </div>
              </div>
              
              {/* Additional Metrics */}
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
                <div className="keyword-metric">
                  <p className="keyword-metric-value text-white">{(keyword.estimated_ctr * 100).toFixed(2)}%</p>
                  <p className="keyword-metric-label">CTR</p>
                </div>
                <div className="keyword-metric">
                  <p className="keyword-metric-value text-white">{keyword.competition_score}</p>
                  <p className="keyword-metric-label">Competition</p>
                </div>
                <div className="keyword-metric">
                  <p className="keyword-metric-value text-white">{keyword.search_volume?.toLocaleString()}</p>
                  <p className="keyword-metric-label">Search Volume</p>
                </div>
                <div className="keyword-metric">
                  <p className="keyword-metric-value text-white">{keyword.relevance_score}</p>
                  <p className="keyword-metric-label">Relevance</p>
                </div>
              </div>
              
              {/* Cost Prediction */}
              {keyword.cost_prediction && (
                <div className="cost-prediction">
                  <h5 className="text-white font-semibold mb-2">Cost Prediction & Estimates</h5>
                  <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                    <div className="keyword-metric">
                      <p className="keyword-metric-value text-white">{JSON.parse(keyword.cost_prediction || '{}').estimated_monthly_clicks?.toLocaleString()}</p>
                      <p className="keyword-metric-label">Monthly Clicks</p>
                    </div>
                    <div className="keyword-metric">
                      <p className="keyword-metric-value text-white">{JSON.parse(keyword.cost_prediction || '{}').estimated_monthly_conversions?.toLocaleString()}</p>
                      <p className="keyword-metric-label">Monthly Conversions</p>
                    </div>
                    <div className="keyword-metric">
                      <p className="keyword-metric-value text-white">${JSON.parse(keyword.cost_prediction || '{}').estimated_monthly_cost?.toLocaleString()}</p>
                      <p className="keyword-metric-label">Monthly Cost</p>
                    </div>
                    <div className="keyword-metric">
                      <p className="keyword-metric-value text-white">${JSON.parse(keyword.cost_prediction || '{}').cost_per_conversion?.toLocaleString()}</p>
                      <p className="keyword-metric-label">Cost/Conversion</p>
                    </div>
                  </div>
                </div>
              )}
              
              {/* AI Explanation */}
              {keyword.explanation && (
                <div className="ai-explanation">
                  <h5 className="text-blue-400 font-semibold mb-2">AI Analysis & Explanation</h5>
                  <div className="text-gray-300 text-sm whitespace-pre-line">
                    {keyword.explanation}
                  </div>
                </div>
              )}
            </div>
          ))}
        </div>
      </div>
    </div>
  );

  // SEO Automation Center
  const renderSeoAutomation = () => (
    <div className="space-y-6">
      {/* Automation Toggle */}
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold text-white mb-6">SEO Automation Center</h2>
        
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center space-x-4">
            <label className="text-white font-medium">Automate Everything:</label>
            <button
              onClick={() => setAutomationEnabled(!automationEnabled)}
              className={`relative inline-flex h-6 w-11 items-center rounded-full transition-colors ${
                automationEnabled 
                  ? 'bg-green-600 hover:bg-green-700' 
                  : 'bg-gray-600 hover:bg-gray-700'
              }`}
            >
              <span className="sr-only">Enable automation</span>
              <span className={`inline-block w-4 h-4 rounded-full transition-transform ${
                automationEnabled ? 'translate-x-6' : 'translate-x-1'
              }`} />
            </button>
          </div>
          {automationEnabled && (
            <span className="text-green-400 text-sm">AI Automation Active</span>
          )}
        </div>

        {/* Website URL Input */}
        <div className="space-y-4">
          <label className="block text-white font-medium mb-2">Website URL:</label>
          <div className="flex space-x-4">
            <input
              type="url"
              value={websiteUrl}
              onChange={(e) => setWebsiteUrl(e.target.value)}
              placeholder="https://yourwebsite.com"
              className="flex-1 px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <button
              onClick={analyzeSite}
              disabled={!websiteUrl || loading}
              className="px-6 py-3 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white rounded-lg font-medium transition-colors"
            >
              {loading ? 'Analyzing...' : 'Analyze Site'}
            </button>
          </div>
        </div>

        {/* Site Analysis Results */}
        {siteAnalysis && (
          <div className="mt-6 p-4 bg-white/5 rounded-lg border border-white/20">
            <h3 className="text-lg font-semibold text-white mb-4">Site Analysis Results</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <p className="text-gray-300 text-sm">Site Intent:</p>
                <p className="text-white font-medium">{siteAnalysis.site_intent}</p>
              </div>
              <div>
                <p className="text-gray-300 text-sm">Primary Keywords:</p>
                <div className="flex flex-wrap gap-2">
                  {siteAnalysis.primary_keywords?.map((keyword, index) => (
                    <span key={index} className="px-3 py-1 bg-blue-600 text-white text-sm rounded-full">
                      {keyword}
                    </span>
                  ))}
                </div>
              </div>
              <div>
                <p className="text-gray-300 text-sm">Content Gaps:</p>
                <ul className="list-disc list-inside text-white text-sm">
                  {siteAnalysis.content_gaps?.map((gap, index) => (
                    <li key={index} className="mb-1">{gap}</li>
                  ))}
                </ul>
              </div>
              <div>
                <p className="text-gray-300 text-sm">Recommended Strategy:</p>
                <p className="text-white">{siteAnalysis.recommended_strategy}</p>
              </div>
            </div>
          </div>
        )}

        {/* Full SEO Report */}
        {seoReport && (
          <div>
            <h3 className="text-xl font-bold text-white mb-4">Comprehensive SEO Report</h3>
            <div className="space-y-4">
              <div className="keyword-card">
                <h4 className="text-white font-semibold mb-3">Performance Insights</h4>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <div className="keyword-metric">
                    <p className="keyword-metric-value text-green-400">{seoReport.keyword_opportunities.total_keywords}</p>
                    <p className="keyword-metric-label">Keyword Opportunities</p>
                  </div>
                  <div className="keyword-metric">
                    <p className="keyword-metric-value text-blue-400">{seoReport.keyword_opportunities.high_priority}</p>
                    <p className="keyword-metric-label">High Priority</p>
                  </div>
                  <div className="keyword-metric">
                    <p className="keyword-metric-value text-purple-400">{seoReport.content_strategy.total_gaps}</p>
                    <p className="keyword-metric-label">Content Gaps</p>
                  </div>
                </div>
              </div>
              
              <div className="keyword-card">
                <h4 className="text-white font-semibold mb-3">Action Plan</h4>
                <div className="space-y-2">
                  {seoReport.action_plan.map((action, index) => (
                    <div key={index} className="p-3 bg-white/5 rounded border border-white/10">
                      <div className="flex items-center justify-between mb-1">
                        <span className="text-white font-medium">{action.action}</span>
                        <span className={`text-sm px-2 py-1 rounded ${
                          action.priority === 'high' ? 'bg-red-500/20 text-red-400' :
                          action.priority === 'medium' ? 'bg-yellow-500/20 text-yellow-400' :
                          'bg-green-500/20 text-green-400'
                        }`}>
                          {action.priority}
                        </span>
                      </div>
                      <p className="text-gray-400 text-sm mb-1">{action.details}</p>
                      <div className="flex justify-between text-xs text-gray-500">
                        <span>Impact: {action.estimated_impact}</span>
                        <span>Time: {action.time_estimate}</span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Easy Campaign Wizard - Real World Feature */}
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold text-white mb-4">🚀 Easy SEO Campaign Creator</h2>
        <p className="text-gray-400 mb-6">Create a complete SEO campaign in minutes. No technical knowledge required!</p>
        
        {easyCampaignWizard.step === 1 && (
          <div className="space-y-4">
            <div>
              <label className="block text-white font-medium mb-2">Business Name</label>
              <input
                type="text"
                value={easyCampaignWizard.businessName}
                onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, businessName: e.target.value})}
                placeholder="Your Business Name"
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-white font-medium mb-2">Website URL</label>
              <input
                type="url"
                value={easyCampaignWizard.website}
                onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, website: e.target.value})}
                placeholder="https://yourwebsite.com"
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <button
              onClick={() => setEasyCampaignWizard({...easyCampaignWizard, step: 2})}
              disabled={!easyCampaignWizard.businessName || !easyCampaignWizard.website}
              className="w-full py-3 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white rounded-lg font-medium transition-colors"
            >
              Next: Choose Industry
            </button>
          </div>
        )}

        {easyCampaignWizard.step === 2 && (
          <div className="space-y-4">
            <div>
              <label className="block text-white font-medium mb-2">Industry</label>
              <select
                value={easyCampaignWizard.industry}
                onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, industry: e.target.value})}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                <option value="">Select your industry</option>
                <option value="E-commerce">E-commerce</option>
                <option value="Services">Services</option>
                <option value="Healthcare">Healthcare</option>
                <option value="Technology">Technology</option>
                <option value="Real Estate">Real Estate</option>
                <option value="Education">Education</option>
                <option value="Restaurant">Restaurant</option>
                <option value="Consulting">Consulting</option>
              </select>
            </div>
            <div>
              <label className="block text-white font-medium mb-2">Monthly Budget ($)</label>
              <input
                type="number"
                value={easyCampaignWizard.budget}
                onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, budget: parseInt(e.target.value)})}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div className="flex space-x-4">
              <button
                onClick={() => setEasyCampaignWizard({...easyCampaignWizard, step: 1})}
                className="flex-1 py-3 bg-gray-600 hover:bg-gray-700 text-white rounded-lg font-medium transition-colors"
              >
                Back
              </button>
              <button
                onClick={() => setEasyCampaignWizard({...easyCampaignWizard, step: 3})}
                disabled={!easyCampaignWizard.industry}
                className="flex-1 py-3 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white rounded-lg font-medium transition-colors"
              >
                Next: Goals
              </button>
            </div>
          </div>
        )}

        {easyCampaignWizard.step === 3 && (
          <div className="space-y-4">
            <label className="block text-white font-medium mb-2">SEO Goals (Select all that apply)</label>
            <div className="grid grid-cols-2 gap-3">
              {['Increase website traffic', 'Generate more leads', 'Improve Google rankings', 'Beat competitors', 'Build brand awareness', 'Increase sales'].map((goal) => (
                <button
                  key={goal}
                  onClick={() => {
                    const newGoals = easyCampaignWizard.goals.includes(goal)
                      ? easyCampaignWizard.goals.filter(g => g !== goal)
                      : [...easyCampaignWizard.goals, goal];
                    setEasyCampaignWizard({...easyCampaignWizard, goals: newGoals});
                  }}
                  className={`p-3 rounded-lg border text-left transition-colors ${
                    easyCampaignWizard.goals.includes(goal)
                      ? 'bg-blue-600 border-blue-500 text-white'
                      : 'bg-white/5 border-white/20 text-gray-300 hover:bg-white/10'
                  }`}
                >
                  {goal}
                </button>
              ))}
            </div>
            <div className="flex items-center space-x-3 mt-4">
              <input
                type="checkbox"
                id="autoOptimize"
                checked={easyCampaignWizard.autoOptimize}
                onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, autoOptimize: e.target.checked})}
                className="w-5 h-5 rounded border-gray-400"
              />
              <label htmlFor="autoOptimize" className="text-white cursor-pointer">
                Enable AI Auto-Optimization
              </label>
            </div>
            <div className="flex space-x-4 mt-6">
              <button
                onClick={() => setEasyCampaignWizard({...easyCampaignWizard, step: 2})}
                className="flex-1 py-3 bg-gray-600 hover:bg-gray-700 text-white rounded-lg font-medium transition-colors"
              >
                Back
              </button>
              <button
                onClick={completeEasyCampaign}
                disabled={easyCampaignWizard.goals.length === 0 || loading}
                className="flex-1 py-3 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 disabled:bg-gray-600 text-white rounded-lg font-medium transition-colors"
              >
                {loading ? 'Creating...' : '🚀 Create My SEO Campaign'}
              </button>
            </div>
          </div>
        )}
      </div>

      {/* SEO Project Tracker */}
      {seoProjects.length > 0 && (
        <div className="glass-card p-6">
          <h2 className="text-2xl font-bold text-white mb-4">📊 Your SEO Projects</h2>
          <div className="space-y-4">
            {seoProjects.map((project) => (
              <div key={project.id} className="p-4 bg-white/5 rounded-lg border border-white/10">
                <div className="flex justify-between items-start mb-3">
                  <div>
                    <h3 className="text-lg font-semibold text-white">{project.name}</h3>
                    <p className="text-gray-400 text-sm">{project.website}</p>
                  </div>
                  <span className="px-3 py-1 bg-green-500/20 text-green-400 text-sm rounded-full">
                    {project.status}
                  </span>
                </div>
                <div className="grid grid-cols-3 gap-4 text-sm">
                  <div>
                    <p className="text-gray-400">Industry</p>
                    <p className="text-white">{project.industry}</p>
                  </div>
                  <div>
                    <p className="text-gray-400">Keywords Tracked</p>
                    <p className="text-white">{project.totalKeywordsTracked || 0}</p>
                  </div>
                  <div>
                    <p className="text-gray-400">Avg Position</p>
                    <p className="text-white">#{project.avgPosition || 'N/A'}</p>
                  </div>
                </div>
                <button
                  onClick={() => {
                    const report = generateMonthlyReport(project.id);
                    alert(`📈 Monthly Report for ${report.projectName}:\n\nOrganic Traffic: ${report.summary.organicTraffic}\nAvg Position: #${report.summary.avgPosition}\nPosition Change: ${report.summary.positionChange} places\n\nTop Performer: "${report.topPerformers[0].keyword}" at position #${report.topPerformers[0].position}`);
                  }}
                  className="mt-3 px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded text-sm transition-colors"
                >
                  View Monthly Report
                </button>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Competitor Tracker */}
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold text-white mb-4">🔍 Competitor Analysis</h2>
        <div className="space-y-4">
          <div className="flex space-x-2">
            <input
              type="url"
              placeholder="Enter competitor website (e.g., https://competitor.com)"
              className="flex-1 px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
              onKeyPress={(e) => {
                if (e.key === 'Enter') {
                  trackCompetitor(e.target.value);
                  e.target.value = '';
                }
              }}
            />
            <button
              onClick={(e) => {
                const input = e.target.previousSibling;
                trackCompetitor(input.value);
                input.value = '';
              }}
              className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition-colors"
            >
              Track
            </button>
          </div>
          
          {seoTracker.competitors.length > 0 && (
            <div className="mt-4 space-y-3">
              {seoTracker.competitors.map((comp) => (
                <div key={comp.id} className="p-3 bg-white/5 rounded border border-white/10">
                  <div className="flex justify-between items-center">
                    <span className="text-white font-medium">{comp.url}</span>
                    <span className="text-sm text-gray-400">Added {new Date(comp.addedAt).toLocaleDateString()}</span>
                  </div>
                  <div className="grid grid-cols-3 gap-2 mt-2 text-sm">
                    <div className="text-center p-2 bg-white/5 rounded">
                      <p className="text-blue-400 font-semibold">{comp.metrics.domainAuthority}</p>
                      <p className="text-gray-500">Domain Authority</p>
                    </div>
                    <div className="text-center p-2 bg-white/5 rounded">
                      <p className="text-green-400 font-semibold">{comp.metrics.backlinks.toLocaleString()}</p>
                      <p className="text-gray-500">Backlinks</p>
                    </div>
                    <div className="text-center p-2 bg-white/5 rounded">
                      <p className="text-purple-400 font-semibold">{comp.metrics.estimatedTraffic.toLocaleString()}</p>
                      <p className="text-gray-500">Est. Traffic</p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );

  // SEO Agency Management Dashboard
  const renderAgencyManagement = () => (
    <div className="space-y-6">
      {/* Agency Overview */}
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold text-white mb-6">🏢 SEO Agency Management</h2>
        <p className="text-gray-400 mb-6">Manage all your SEO clients, track CPC, monitor profits, and automate reporting</p>
        
        {/* Agency Stats */}
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4 mb-6">
          <div className="text-center p-4 bg-white/5 rounded-lg">
            <p className="text-3xl font-bold text-blue-400">{agencyDashboard.totalClients}</p>
            <p className="text-gray-400 text-sm">Total Clients</p>
          </div>
          <div className="text-center p-4 bg-white/5 rounded-lg">
            <p className="text-3xl font-bold text-green-400">${agencyDashboard.totalRevenue.toLocaleString()}</p>
            <p className="text-gray-400 text-sm">Monthly Revenue</p>
          </div>
          <div className="text-center p-4 bg-white/5 rounded-lg">
            <p className="text-3xl font-bold text-yellow-400">${agencyDashboard.totalSpend.toLocaleString()}</p>
            <p className="text-gray-400 text-sm">Ad Spend</p>
          </div>
          <div className="text-center p-4 bg-white/5 rounded-lg">
            <p className="text-3xl font-bold text-purple-400">{agencyDashboard.avgClientROI}%</p>
            <p className="text-gray-400 text-sm">Avg ROI</p>
          </div>
          <div className="text-center p-4 bg-white/5 rounded-lg">
            <p className="text-3xl font-bold text-orange-400">{agencyDashboard.activeCampaigns}</p>
            <p className="text-gray-400 text-sm">Active Campaigns</p>
          </div>
          <div className="text-center p-4 bg-white/5 rounded-lg">
            <p className="text-3xl font-bold text-cyan-400">{agencyDashboard.totalKeywordsManaged}</p>
            <p className="text-gray-400 text-sm">Keywords Managed</p>
          </div>
        </div>

        {/* Bulk Actions */}
        <div className="flex flex-wrap gap-3 mb-6">
          <button
            onClick={() => {
              if (agencyClients.length === 0) {
                alert('Add clients first!');
                return;
              }
              const allClientIds = agencyClients.map(c => c.id);
              bulkGenerateKeywords(allClientIds);
            }}
            disabled={loading || agencyClients.length === 0}
            className="px-4 py-2 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white rounded-lg text-sm transition-colors"
          >
            🔑 Generate Keywords for All Clients
          </button>
          <button
            onClick={automateAllClientReports}
            disabled={loading || agencyClients.length === 0}
            className="px-4 py-2 bg-green-600 hover:bg-green-700 disabled:bg-gray-600 text-white rounded-lg text-sm transition-colors"
          >
            📊 Generate All Reports
          </button>
          <button
            onClick={() => {
              // Add demo clients if none exist
              if (agencyClients.length === 0) {
                const demoClients = [
                  { businessName: 'ABC Dental', website: 'https://abcdental.com', industry: 'Healthcare', budget: 2000, email: 'contact@abcdental.com' },
                  { businessName: 'Tech Solutions Inc', website: 'https://techsolutions.com', industry: 'Technology', budget: 5000, email: 'info@techsolutions.com' },
                  { businessName: 'Fresh Eats Restaurant', website: 'https://fresheats.com', industry: 'Restaurant', budget: 1500, email: 'hello@fresheats.com' }
                ];
                demoClients.forEach(client => addAgencyClient(client));
                alert('✅ Added 3 demo clients!');
              } else {
                alert('Clients already exist!');
              }
            }}
            className="px-4 py-2 bg-purple-600 hover:bg-purple-700 text-white rounded-lg text-sm transition-colors"
          >
            ➕ Add Demo Clients
          </button>
        </div>
      </div>

      {/* Add New Client Form */}
      <div className="glass-card p-6">
        <h3 className="text-xl font-semibold text-white mb-4">➕ Add New Client</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <input
            type="text"
            placeholder="Business Name"
            className="px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
            onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, businessName: e.target.value})}
          />
          <input
            type="url"
            placeholder="Website URL"
            className="px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
            onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, website: e.target.value})}
          />
          <select
            className="px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, industry: e.target.value})}
          >
            <option value="">Select Industry</option>
            <option value="Healthcare">Healthcare</option>
            <option value="Technology">Technology</option>
            <option value="E-commerce">E-commerce</option>
            <option value="Restaurant">Restaurant</option>
            <option value="Real Estate">Real Estate</option>
            <option value="Education">Education</option>
            <option value="Services">Services</option>
          </select>
          <input
            type="number"
            placeholder="Monthly Budget ($)"
            className="px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
            onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, budget: parseInt(e.target.value)})}
          />
          <input
            type="email"
            placeholder="Client Email"
            className="px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
            onChange={(e) => setEasyCampaignWizard({...easyCampaignWizard, email: e.target.value})}
          />
          <button
            onClick={() => {
              if (easyCampaignWizard.businessName && easyCampaignWizard.website) {
                addAgencyClient(easyCampaignWizard);
                setEasyCampaignWizard({
                  step: 1,
                  businessName: '',
                  website: '',
                  industry: '',
                  goals: [],
                  budget: 500,
                  autoOptimize: true
                });
                alert('✅ Client added successfully!');
              } else {
                alert('Please fill in business name and website');
              }
            }}
            className="px-4 py-3 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white rounded-lg font-medium transition-colors"
          >
            Add Client
          </button>
        </div>
      </div>

      {/* Client List */}
      {agencyClients.length > 0 && (
        <div className="glass-card p-6">
          <h3 className="text-xl font-semibold text-white mb-4">👥 Your Clients ({agencyClients.length})</h3>
          <div className="space-y-4">
            {agencyClients.map((client) => (
              <div key={client.id} className="p-4 bg-white/5 rounded-lg border border-white/10">
                <div className="flex justify-between items-start mb-3">
                  <div>
                    <h4 className="text-lg font-semibold text-white">{client.name}</h4>
                    <p className="text-gray-400 text-sm">{client.website}</p>
                    <p className="text-gray-500 text-sm">{client.email}</p>
                  </div>
                  <div className="text-right">
                    <p className="text-green-400 font-semibold">${client.monthlyBudget}/mo</p>
                    <span className="px-2 py-1 bg-green-500/20 text-green-400 text-xs rounded">
                      {client.status}
                    </span>
                  </div>
                </div>
                
                <div className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-4 text-sm">
                  <div className="text-center p-2 bg-white/5 rounded">
                    <p className="text-blue-400 font-semibold">{client.keywords?.length || 0}</p>
                    <p className="text-gray-500">Keywords</p>
                  </div>
                  <div className="text-center p-2 bg-white/5 rounded">
                    <p className="text-purple-400 font-semibold">{client.campaigns?.length || 0}</p>
                    <p className="text-gray-500">Campaigns</p>
                  </div>
                  <div className="text-center p-2 bg-white/5 rounded">
                    <p className="text-orange-400 font-semibold">
                      {client.cpcHistory?.length > 0 
                        ? `$${(client.cpcHistory.reduce((s, e) => s + parseFloat(e.cpc), 0) / client.cpcHistory.length).toFixed(2)}`
                        : '$0.00'}
                    </p>
                    <p className="text-gray-500">Avg CPC</p>
                  </div>
                  <div className="text-center p-2 bg-white/5 rounded">
                    <p className="text-green-400 font-semibold">{client.avgROI || 0}%</p>
                    <p className="text-gray-500">ROI</p>
                  </div>
                </div>

                <div className="flex flex-wrap gap-2">
                  <button
                    onClick={() => generateKeywordsForClient(client.id)}
                    disabled={loading}
                    className="px-3 py-1 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-600 text-white rounded text-sm transition-colors"
                  >
                    🔑 Keywords
                  </button>
                  <button
                    onClick={() => {
                      const report = generateClientReport(client.id);
                      alert(`📊 Report for ${report.clientName}:\n\nKeywords: ${report.summary.totalKeywords}\nAvg CPC: ${report.summary.avgCPC}\nROI: ${report.summary.avgROI}\n\nRecommendations:\n${report.recommendations.join('\n')}`);
                    }}
                    className="px-3 py-1 bg-green-600 hover:bg-green-700 text-white rounded text-sm transition-colors"
                  >
                    📊 Report
                  </button>
                  <button
                    onClick={() => {
                      // Simulate tracking CPC
                      trackClientCPC(client.id, `${client.industry} services`, (Math.random() * 5 + 2).toFixed(2));
                      alert(`✅ Tracked CPC for ${client.name}`);
                    }}
                    className="px-3 py-1 bg-yellow-600 hover:bg-yellow-700 text-white rounded text-sm transition-colors"
                  >
                    💰 Track CPC
                  </button>
                  <button
                    onClick={() => {
                      // Simulate profit monitoring
                      const revenue = Math.random() * 5000 + 2000;
                      const spend = Math.random() * 2000 + 500;
                      monitorClientProfit(client.id, revenue, spend);
                      alert(`✅ Monitored profit for ${client.name}:\nRevenue: $${revenue.toFixed(2)}\nSpend: $${spend.toFixed(2)}\nProfit: $${(revenue - spend).toFixed(2)}`);
                    }}
                    className="px-3 py-1 bg-purple-600 hover:bg-purple-700 text-white rounded text-sm transition-colors"
                  >
                    📈 Track Profit
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Automated Reports Section */}
      {automatedReports.length > 0 && (
        <div className="glass-card p-6">
          <h3 className="text-xl font-semibold text-white mb-4">📋 Generated Reports ({automatedReports.length})</h3>
          <div className="space-y-2">
            {automatedReports.slice(-5).map((report, index) => (
              <div key={index} className="p-3 bg-white/5 rounded border border-white/10 flex justify-between items-center">
                <div>
                  <p className="text-white font-medium">{report.clientName}</p>
                  <p className="text-gray-400 text-sm">{new Date(report.generatedAt).toLocaleString()}</p>
                </div>
                <div className="text-right">
                  <p className="text-green-400 font-semibold">{report.summary.avgROI} ROI</p>
                  <p className="text-gray-500 text-sm">{report.summary.totalKeywords} keywords</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );

  const renderCampaigns = () => (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold text-white mb-6">Campaign Command Center</h2>
        
        {selectedKeyword && (
          <div className="mb-4 p-4 bg-blue-500/20 border border-blue-500/50 rounded-lg">
            <h4 className="text-blue-400 font-semibold mb-2">Selected Keyword: {selectedKeyword.keyword}</h4>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
              <div>
                <p className="text-gray-400">Predicted CPC</p>
                <p className="text-white font-medium">${selectedKeyword.predicted_cpc}</p>
              </div>
              <div>
                <p className="text-gray-400">Predicted CTR</p>
                <p className="text-white font-medium">{(selectedKeyword.predicted_ctr * 100).toFixed(2)}%</p>
              </div>
              <div>
                <p className="text-gray-400">Search Intent</p>
                <p className="text-white font-medium capitalize">{selectedKeyword.search_intent}</p>
              </div>
              <div>
                <p className="text-gray-400">Quality Score</p>
                <p className="text-white font-medium">{selectedKeyword.quality_score}</p>
              </div>
            </div>
          </div>
        )}

        <form onSubmit={createCampaign} className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">Campaign Name</label>
              <input
                type="text"
                value={campaignForm.name}
                onChange={(e) => setCampaignForm({...campaignForm, name: e.target.value})}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="Summer Sale Campaign"
                required
              />
            </div>
            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">Target Keyword</label>
              <input
                type="text"
                value={campaignForm.keyword}
                onChange={(e) => setCampaignForm({...campaignForm, keyword: e.target.value})}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="running shoes"
                required
              />
            </div>
            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">Product Price ($)</label>
              <input
                type="number"
                step="0.01"
                value={campaignForm.product_price}
                onChange={(e) => setCampaignForm({...campaignForm, product_price: e.target.value})}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="149.99"
                required
              />
            </div>
            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">Budget ($)</label>
              <input
                type="number"
                step="0.01"
                value={campaignForm.budget}
                onChange={(e) => setCampaignForm({...campaignForm, budget: e.target.value})}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="2000"
                required
              />
            </div>
            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">Target CVR</label>
              <input
                type="number"
                step="0.001"
                value={campaignForm.target_cvr}
                onChange={(e) => setCampaignForm({...campaignForm, target_cvr: e.target.value})}
                className="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500"
                placeholder="0.04"
                required
              />
            </div>
            <div>
              <label className="block text-gray-300 text-sm font-medium mb-2">AI Predicted CPC</label>
              <input
                type="number"
                step="0.01"
                value={campaignForm.predicted_cpc}
                readOnly
                className="w-full px-4 py-3 bg-blue-500/20 border border-blue-500/50 rounded-lg text-blue-400"
              />
            </div>
          </div>
          <button
            type="submit"
            disabled={loading}
            className="w-full py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white font-semibold rounded-lg hover:from-blue-600 hover:to-purple-600 transition-all duration-200 disabled:opacity-50"
          >
            {loading ? 'Creating...' : 'Launch Campaign with AI Predictions'}
          </button>
        </form>
      </div>

      {/* Existing Campaigns */}
      <div className="glass-card p-6">
        <h3 className="text-xl font-bold text-white mb-4">Active Campaigns</h3>
        <div className="space-y-3">
          {campaigns.map((campaign) => (
            <div key={campaign.id} className="bg-white/5 rounded-lg p-4 border border-white/10">
              <div className="flex items-center justify-between">
                <div>
                  <h4 className="text-white font-semibold">{campaign.name}</h4>
                  <p className="text-gray-400 text-sm">{campaign.keyword} - ${campaign.product_price}</p>
                  <p className="text-blue-400 text-xs">AI CPC: ${campaign.predicted_cpc} | Target CVR: {(campaign.target_cvr * 100).toFixed(1)}%</p>
                </div>
                <button
                  onClick={() => generateAds(campaign.id)}
                  className="bg-blue-500 hover:bg-blue-600 text-white px-4 py-2 rounded text-sm transition-colors"
                >
                  Generate Ads
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );

  // Ad Approval Workspace
  const renderApproval = () => (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold text-white mb-6">Human-in-the-Loop Approval Workspace</h2>
        <p className="text-gray-400 mb-6">Review, Edit, and Approve AI-Generated Ads with Financial Gating</p>
        
        <div className="space-y-4">
          {pendingAds.map((ad) => (
            <div key={ad.ad_id} className="ad-approval-card">
              {/* Ad Content */}
              <div className="mb-4">
                <h4 className="text-white font-semibold text-lg">{ad.headline}</h4>
                <p className="text-gray-300">{ad.description}</p>
                <span className="text-blue-400 text-sm">CTA: {ad.cta}</span>
              </div>
              
              {/* Performance Forecast */}
              <div className="mb-4 p-3 bg-blue-500/20 border border-blue-500/50 rounded">
                <h5 className="text-blue-400 font-medium mb-2">AI Performance Forecast</h5>
                <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                  <div>
                    <p className="text-gray-400">Predicted CPC</p>
                    <p className="text-white font-medium">${ad.predicted_cpc}</p>
                  </div>
                  <div>
                    <p className="text-gray-400">Predicted CTR</p>
                    <p className="text-white font-medium">{(ad.predicted_ctr * 100).toFixed(2)}%</p>
                  </div>
                  <div>
                    <p className="text-gray-400">Quality Score</p>
                    <p className="text-white font-medium">{ad.quality_score}/1.0</p>
                  </div>
                  <div>
                    <p className="text-gray-400">Campaign</p>
                    <p className="text-white font-medium">{ad.campaign_name}</p>
                  </div>
                </div>
              </div>
              
              {/* Cost Warning */}
              {ad.cost_warning && (
                <div className="mb-4 p-3 bg-yellow-500/20 border border-yellow-500/50 rounded">
                  <p className="text-yellow-400 text-sm flex items-center">
                    <AlertTriangle className="w-4 h-4 mr-2" />
                    {ad.cost_warning}
                  </p>
                </div>
              )}
              
              {/* Action Buttons */}
              <div className="flex gap-3 flex-wrap">
                <button
                  onClick={() => approveAd(ad.ad_id, true, 5, 'Excellent ad copy')}
                  className="approval-button bg-green-500 hover:bg-green-600 text-white px-4 py-2 rounded text-sm transition-colors flex items-center"
                >
                  <ThumbsUp className="w-4 h-4 mr-2" />
                  Approve (5★)
                </button>
                <button
                  onClick={() => approveAd(ad.ad_id, false, 2, 'Needs improvement')}
                  className="approval-button bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded text-sm transition-colors flex items-center"
                >
                  <ThumbsDown className="w-4 h-4 mr-2" />
                  Reject
                </button>
                <button
                  onClick={() => {
                    const newHeadline = prompt('Edit headline:', ad.headline);
                    const newDesc = prompt('Edit description:', ad.description);
                    const newCta = prompt('Edit CTA:', ad.cta);
                    if (newHeadline && newDesc && newCta) {
                      editAd(ad.ad_id, newHeadline, newDesc, newCta);
                    }
                  }}
                  className="approval-button bg-yellow-500 hover:bg-yellow-600 text-white px-4 py-2 rounded text-sm transition-colors flex items-center"
                >
                  <Edit3 className="w-4 h-4 mr-2" />
                  Edit & Re-predict
                </button>
                {ad.status === 'approved' && (
                  <button
                    onClick={() => publishAd(ad.ad_id)}
                    className="publish-button approval-button text-white px-4 py-2 rounded text-sm transition-colors flex items-center"
                  >
                    <Send className="w-4 h-4 mr-2" />
                    Publish to Production
                  </button>
                )}
              </div>
            </div>
          ))}
          {pendingAds.length === 0 && (
            <div className="text-center py-8">
              <CheckCircle className="w-12 h-12 text-green-400 mx-auto mb-4" />
              <p className="text-gray-400">No pending ads. All ads have been reviewed!</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );

  // Performance Reports
  const renderReports = () => (
    <div className="space-y-6">
      <div className="glass-card p-6">
        <h2 className="text-2xl font-bold text-white mb-6">Performance Reports & Historical ROI</h2>
        
        <div className="overflow-x-auto">
          <table className="w-full text-left">
            <thead>
              <tr className="border-b border-white/10">
                <th className="pb-3 text-gray-400 font-medium">Campaign</th>
                <th className="pb-3 text-gray-400 font-medium">Keyword</th>
                <th className="pb-3 text-gray-400 font-medium">Budget</th>
                <th className="pb-3 text-gray-400 font-medium">Revenue</th>
                <th className="pb-3 text-gray-400 font-medium">Cost</th>
                <th className="pb-3 text-gray-400 font-medium">Profit</th>
                <th className="pb-3 text-gray-400 font-medium">ROAS</th>
                <th className="pb-3 text-gray-400 font-medium">Status</th>
              </tr>
            </thead>
            <tbody>
              {reports.map((report) => (
                <tr key={report.id} className="border-b border-white/5">
                  <td className="py-3 text-white">{report.name}</td>
                  <td className="py-3 text-gray-400">{report.keyword}</td>
                  <td className="py-3 text-gray-400">${report.budget}</td>
                  <td className="py-3 text-green-400">${report.total_revenue?.toFixed(2) || '0.00'}</td>
                  <td className="py-3 text-red-400">${report.total_cost?.toFixed(2) || '0.00'}</td>
                  <td className={`py-3 ${getProfitColor(report.total_profit || 0)}`}>
                    ${report.total_profit?.toFixed(2) || '0.00'}
                  </td>
                  <td className="py-3 text-yellow-400">{report.avg_roas?.toFixed(2) || '0.00'}x</td>
                  <td className="py-3">
                    <span className={`px-2 py-1 rounded text-xs ${
                      report.total_profit > 0 ? 'bg-green-500/20 text-green-400' : 
                      report.total_profit < 0 ? 'bg-red-500/20 text-red-400' : 
                      'bg-yellow-500/20 text-yellow-400'
                    }`}>
                      {report.total_profit > 0 ? 'PROFIT' : report.total_profit < 0 ? 'LOSS' : 'BREAKEVEN'}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );

  // Main render - no login required
  return (
    <div className="min-h-screen bg-[#020617] text-white">
      {/* Sidebar */}
      <div className={`fixed left-0 top-0 h-full w-64 glass-sidebar transform transition-transform duration-300 z-40 ${sidebarOpen ? 'translate-x-0' : '-translate-x-full'}`}>
        <div className="p-4">
          <div className="flex items-center justify-between mb-8">
            <h1 className="text-2xl font-bold text-white">AdROI</h1>
            <button
              onClick={() => setSidebarOpen(false)}
              className="text-gray-400 hover:text-white"
            >
              <X className="w-6 h-6" />
            </button>
          </div>
          
          <nav className="space-y-2">
            <button
              onClick={() => setActiveTab('dashboard')}
              className={`w-full text-left px-4 py-3 rounded-lg transition-all duration-200 ${
                activeTab === 'dashboard' 
                  ? 'bg-blue-600 text-white' 
                  : 'text-gray-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <div className="flex items-center space-x-3">
                <BarChart3 className="w-5 h-5" />
                <span>Dashboard</span>
              </div>
            </button>
            
            <button
              onClick={() => setActiveTab('keywords')}
              className={`w-full text-left px-4 py-3 rounded-lg transition-all duration-200 ${
                activeTab === 'keywords' 
                  ? 'bg-blue-600 text-white' 
                  : 'text-gray-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <div className="flex items-center space-x-3">
                <Search className="w-5 h-5" />
                <span>Keyword Research Lab</span>
              </div>
            </button>
            
            <button
              onClick={() => setActiveTab('campaigns')}
              className={`w-full text-left px-4 py-3 rounded-lg transition-all duration-200 ${
                activeTab === 'campaigns' 
                  ? 'bg-blue-600 text-white' 
                  : 'text-gray-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <div className="flex items-center space-x-3">
                <Target className="w-5 h-5" />
                <span>Campaign Command</span>
              </div>
            </button>
            
            <button
              onClick={() => setActiveTab('approval')}
              className={`w-full text-left px-4 py-3 rounded-lg transition-all duration-200 ${
                activeTab === 'approval' 
                  ? 'bg-blue-600 text-white' 
                  : 'text-gray-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <div className="flex items-center space-x-3">
                <CheckCircle className="w-5 h-5" />
                <span>Ad Approval Workspace</span>
                {pendingAds.length > 0 && (
                  <span className="ml-auto bg-red-500 text-white text-xs px-2 py-1 rounded-full">
                    {pendingAds.length}
                  </span>
                )}
              </div>
            </button>
            
            <button
              onClick={() => setActiveTab('reports')}
              className={`w-full text-left px-4 py-3 rounded-lg transition-all duration-200 ${
                activeTab === 'reports' 
                  ? 'bg-blue-600 text-white' 
                  : 'text-gray-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <div className="flex items-center space-x-3">
                <FileText className="w-5 h-5" />
                <span>Performance Reports</span>
              </div>
            </button>
            
            <button
              onClick={() => setActiveTab('seo-automation')}
              className={`w-full text-left px-4 py-3 rounded-lg transition-all duration-200 ${
                activeTab === 'seo-automation' 
                  ? 'bg-blue-600 text-white' 
                  : 'text-gray-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <div className="flex items-center space-x-3">
                <Zap className="w-5 h-5" />
                <span>SEO Automation</span>
              </div>
            </button>
            
            <button
              onClick={() => setActiveTab('agency')}
              className={`w-full text-left px-4 py-3 rounded-lg transition-all duration-200 ${
                activeTab === 'agency' 
                  ? 'bg-blue-600 text-white' 
                  : 'text-gray-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <div className="flex items-center space-x-3">
                <Briefcase className="w-5 h-5" />
                <span>SEO Agency</span>
              </div>
            </button>
            
            <button
              onClick={() => setActiveTab('automation')}
              className={`w-full text-left px-4 py-3 rounded-lg transition-all duration-200 ${
                activeTab === 'automation' 
                  ? 'bg-blue-600 text-white' 
                  : 'text-gray-300 hover:bg-white/10 hover:text-white'
              }`}
            >
              <div className="flex items-center space-x-3">
                <Settings className="w-5 h-5" />
                <span>Automation</span>
              </div>
            </button>
          </nav>
        </div>
      </div>

      {/* Main Content */}
      <div className="lg:ml-64">
        {/* Mobile Header */}
        <div className="lg:hidden p-4 flex items-center justify-between glass-card">
          <button onClick={() => setSidebarOpen(!sidebarOpen)} className="p-2 rounded-lg glass-button text-white">
            {sidebarOpen ? <X className="w-6 h-6" /> : <Menu className="w-6 h-6" />}
          </button>
          <h1 className="text-white font-bold">AdROI</h1>
          <div className="w-10"></div>
        </div>

        {/* Desktop Header */}
        <div className="hidden lg:block p-6 border-b border-white/10">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-white">
                {navigation.find(nav => nav.id === activeTab)?.name || 'Dashboard'}
              </h1>
              <p className="text-gray-400">AI-Driven Advertising Optimization - by Sathish B</p>
            </div>
            <div className="text-right">
              <p className="text-white font-medium">{user?.company_name}</p>
              <p className="text-gray-400 text-sm">{user?.email}</p>
            </div>
          </div>
        </div>

        {/* Page Content */}
        <div className="p-6">
          {error && (
            <div className="mb-6 bg-red-500/20 border border-red-500/50 rounded-lg p-4">
              <p className="text-red-300 flex items-center">
                <AlertCircle className="w-4 h-4 mr-2" />
                {error}
              </p>
            </div>
          )}

          {activeTab === 'dashboard' && renderDashboard()}
          {activeTab === 'keywords' && renderKeywords()}
          {activeTab === 'seo' && renderSEO()}
          {activeTab === 'agency' && renderAgencyManagement()}
          {activeTab === 'campaigns' && renderCampaigns()}
          {activeTab === 'approval' && renderApproval()}
          {activeTab === 'reports' && renderReports()}
          {activeTab === 'settings' && (
            <div className="glass-card p-8 text-center">
              <Settings className="w-16 h-16 text-gray-400 mx-auto mb-4" />
              <h3 className="text-xl font-semibold mb-2 text-white">Settings</h3>
              <p className="text-gray-400">Research Alignment Settings</p>
              <div className="mt-4 text-left max-w-md mx-auto">
                <div className="bg-white/5 rounded-lg p-4 border border-white/10">
                  <p className="text-gray-300 text-sm mb-2">Predictive Accuracy Target: 95%</p>
                  <p className="text-gray-300 text-sm mb-2">Model: Linear Regression</p>
                  <p className="text-gray-300 text-sm">Author: Sathish B</p>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Mobile Sidebar Overlay */}
      {sidebarOpen && (
        <div className="fixed inset-0 bg-black/50 z-40 lg:hidden" onClick={() => setSidebarOpen(false)} />
      )}
    </div>
  );
};

export default CompleteAdROIApp;
