import axios from 'axios';
import type { Post, ContentIdea, ContentTopic, GraphData, TextAnalysis, DashboardAnalytics } from '../types';

const api = axios.create({
  baseURL: '/api/v1',
  headers: {
    'Content-Type': 'application/json',
  },
});

// Posts API
export const postsApi = {
  getAll: (params?: { status?: string; platform?: string }) =>
    api.get<Post[]>('/posts/', { params }),
  
  getById: (id: number) =>
    api.get<Post>(`/posts/${id}`),
  
  create: (data: { title: string; content: string; platform: string; scheduled_at?: string }) =>
    api.post<Post>('/posts/', data),
  
  update: (id: number, data: Partial<Post>) =>
    api.put<Post>(`/posts/${id}`, data),
  
  delete: (id: number) =>
    api.delete(`/posts/${id}`),
  
  publish: (id: number) =>
    api.post<Post>(`/posts/${id}/publish`),
  
  analyze: (id: number) =>
    api.post<TextAnalysis>(`/posts/${id}/analyze`),
};

// Ideas API
export const ideasApi = {
  getAll: (params?: { status_filter?: string; category?: string }) =>
    api.get<ContentIdea[]>('/ideas/', { params }),
  
  getById: (id: number) =>
    api.get<ContentIdea>(`/ideas/${id}`),
  
  create: (data: { title: string; description?: string; category?: string; tags?: string }) =>
    api.post<ContentIdea>('/ideas/', data),
  
  update: (id: number, data: Partial<ContentIdea>) =>
    api.put<ContentIdea>(`/ideas/${id}`, data),
  
  delete: (id: number) =>
    api.delete(`/ideas/${id}`),
  
  convert: (id: number) =>
    api.post<ContentIdea>(`/ideas/${id}/convert`),
};

// Topics API
export const topicsApi = {
  getAll: () =>
    api.get<ContentTopic[]>('/topics/'),
  
  getGraphData: () =>
    api.get<GraphData>('/topics/graph'),
  
  create: (data: { name: string; description?: string; category?: string; color?: string; parent_id?: number }) =>
    api.post<ContentTopic>('/topics/', data),
  
  delete: (id: number) =>
    api.delete(`/topics/${id}`),
};

// Analytics API
export const analyticsApi = {
  getDashboard: () =>
    api.get<DashboardAnalytics>('/dashboard'),
  
  analyzeText: (text: string) =>
    api.post<TextAnalysis>('/analyze', { text }),
};
