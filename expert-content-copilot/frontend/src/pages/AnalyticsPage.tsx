import { Box, Typography, Paper, Grid, CircularProgress } from '@mui/material';
import { useQuery } from '@tanstack/react-query';
import { analyticsApi } from '../services/api';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, LineChart, Line } from 'recharts';

export default function AnalyticsPage() {
  const { data: analytics, isLoading } = useQuery({
    queryKey: ['analytics'],
    queryFn: async () => {
      const response = await analyticsApi.getDashboard();
      return response.data;
    },
  });

  if (isLoading) {
    return (
      <Box sx={{ display: 'flex', justifyContent: 'center', mt: 8 }}>
        <CircularProgress />
      </Box>
    );
  }

  const chartData = analytics?.platform_metrics?.map((metric) => ({
    name: metric.platform,
    posts: metric.total_posts,
    views: Math.round(metric.avg_views),
    likes: Math.round(metric.avg_likes),
  })) || [];

  return (
    <Box>
      <Typography variant="h4" fontWeight="bold" gutterBottom>
        Аналитика
      </Typography>

      <Grid container spacing={3}>
        {/* Overview Cards */}
        <Grid size={{ xs: 12, md: 4 }}>
          <Paper sx={{ p: 3, textAlign: 'center' }}>
            <Typography variant="h3" color="primary" fontWeight="bold">
              {analytics?.total_posts || 0}
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Всего публикаций
            </Typography>
          </Paper>
        </Grid>
        <Grid size={{ xs: 12, md: 4 }}>
          <Paper sx={{ p: 3, textAlign: 'center' }}>
            <Typography variant="h3" color="success.main" fontWeight="bold">
              {analytics?.total_views || 0}
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Общий охват
            </Typography>
          </Paper>
        </Grid>
        <Grid size={{ xs: 12, md: 4 }}>
          <Paper sx={{ p: 3, textAlign: 'center' }}>
            <Typography variant="h3" color="secondary.main" fontWeight="bold">
              {analytics?.total_likes || 0}
            </Typography>
            <Typography variant="body1" color="text.secondary">
              Всего лайков
            </Typography>
          </Paper>
        </Grid>

        {/* Platform Metrics Chart */}
        <Grid size={{ xs: 12, md: 8 }}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Метрики по платформам
            </Typography>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Legend />
                <Bar dataKey="posts" fill="#003366" name="Посты" />
                <Bar dataKey="views" fill="#006699" name="Просмотры (ср.)" />
                <Bar dataKey="likes" fill="#00994c" name="Лайки (ср.)" />
              </BarChart>
            </ResponsiveContainer>
          </Paper>
        </Grid>

        {/* Top Posts */}
        <Grid size={{ xs: 12, md: 4 }}>
          <Paper sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom>
              Топ публикаций
            </Typography>
            {analytics?.top_posts?.map((post, index) => (
              <Box key={post.id} sx={{ mb: 2, p: 2, bgcolor: '#f5f7fa', borderRadius: 1 }}>
                <Typography variant="subtitle2" fontWeight="bold">
                  #{index + 1} {post.title}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  👁 {post.analytics?.views || 0} просмотров
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  ❤️ {post.analytics?.likes || 0} лайков
                </Typography>
              </Box>
            ))}
            {(!analytics?.top_posts || analytics.top_posts.length === 0) && (
              <Typography variant="body2" color="text.secondary">
                Нет данных
              </Typography>
            )}
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
}
