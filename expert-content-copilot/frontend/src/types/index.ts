export interface Post {
  id: number;
  title: string;
  content: string;
  status: 'draft' | 'scheduled' | 'published' | 'archived';
  platform: 'telegram' | 'vkontakte' | 'custom';
  scheduled_at: string | null;
  published_at: string | null;
  created_at: string;
  updated_at: string | null;
  analytics?: PostAnalytics;
}

export interface PostAnalytics {
  id: number;
  post_id: number;
  views: number;
  likes: number;
  comments: number;
  shares: number;
  reach: number;
  engagement_rate: number;
}

export interface ContentIdea {
  id: number;
  title: string;
  description: string | null;
  status: 'idea' | 'in_work' | 'published';
  category: string | null;
  tags: string | null;
  created_at: string;
  updated_at: string | null;
}

export interface ContentTopic {
  id: number;
  name: string;
  description: string | null;
  category: string | null;
  color: string;
  parent_id: number | null;
  children?: ContentTopic[];
}

export interface GraphData {
  nodes: GraphNode[];
  links: GraphLink[];
}

export interface GraphNode {
  id: number;
  name: string;
  category: string | null;
  color: string;
  description: string | null;
}

export interface GraphLink {
  source: number;
  target: number;
}

export interface TextAnalysis {
  grammar_issues: string[];
  style_suggestions: string[];
  title_variants: string[];
  readability_score: number;
  sentiment: string;
  seo_keywords: string[];
}

export interface DashboardAnalytics {
  total_posts: number;
  total_views: number;
  total_likes: number;
  top_posts: Post[];
  platform_metrics: PlatformMetrics[];
}

export interface PlatformMetrics {
  platform: string;
  total_posts: number;
  avg_views: number;
  avg_likes: number;
  avg_comments: number;
}
